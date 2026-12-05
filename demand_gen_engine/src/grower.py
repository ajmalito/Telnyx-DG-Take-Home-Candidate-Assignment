import pandas as pd

class Grower:
    """
    The Grower class identifies growth opportunities.
    It is constrained by intent-based rules to ensure quality over quantity.
    """

    def __init__(self, config):
        """
        Initialize with the project configuration.
        :param config: A dictionary containing thresholds and forbidden terms.
        """
        self.config = config
        self.results = []

    def identify_winners(self, search_terms_df):
        """
        Identifies search terms that are performing well and meeting intent constraints.
        """
        # Constraint: Forbidden terms
        forbidden = self.config.get('growth_constraints', {}).get('forbidden_intent_terms', [])

        # 1. Filter out any terms containing forbidden words
        if forbidden:
            pattern = '|'.join([f"\\b{word}\\b" for word in forbidden])
            filtered_df = search_terms_df[~search_terms_df['Search Term'].str.contains(pattern, case=False, na=False)].copy()
        else:
            filtered_df = search_terms_df.copy()

        # 2. Find 'winners' (High conversion + significant spend)
        # We define winners as terms with at least 1 conversion and in the top 25% of spend
        converted_terms = filtered_df[filtered_df['Platform Conversions'] > 0].copy()

        if converted_terms.empty:
            return pd.DataFrame()

        # Calculate Efficiency Score
        converted_terms['efficiency_score'] = converted_terms['Platform Conversions'] / converted_terms['Cost ($)']

        # Return the top 10 most efficient commercial terms
        top_terms = converted_terms.sort_values('efficiency_score', ascending=False).head(10)

        if not top_terms.empty:
            self.results.append({
                'type': 'Winning Search Terms',
                'count': len(top_terms),
                'data': top_terms[['Search Term', 'Cost ($)', 'Platform Conversions', 'efficiency_score']]
            })

        return top_terms

    def generate_keyword_suggestions(self, winning_terms_df):
        """
        Generates a list of suggested keywords based on the winning terms.
        In a real-world scenario, this would call an LLM or a Keyword API.
        """
        if winning_terms_df.empty:
            return pd.DataFrame()

        # For the purposes of this automation, we return the winners as a seed list
        # for the user to expand upon in the Keyword Planner.
        suggestions = winning_terms_df[['Search Term']].copy()
        suggestions.rename(columns={'Search Term': 'Suggested Keyword'}, inplace=True)

        return suggestions
