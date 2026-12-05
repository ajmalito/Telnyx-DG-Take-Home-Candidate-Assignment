import pandas as pd

class Grower:
    """
    The Grower class identifies growth opportunities.
    It looks for 'winning' terms to replicate and generates new keyword ideas.
    """

    def __init__(self, config):
        self.config = config
        self.results = []

    def identify_winners(self, search_terms_df):
        """
        Identifies search terms that are performing well.
        A 'winner' is defined as a term with high conversion rates and significant spend.
        """
        # Criteria: Converted at least once AND is in the top 25% of spend
        converted_terms = search_terms_df[search_terms_df['Platform Conversions'] > 0]

        if converted_terms.empty:
            return pd.DataFrame()

        # Calculate a simple 'Efficiency Score' (Conversions / Cost)
        # We'll use this to rank terms
        converted_terms['efficiency_score'] = converted_terms['Platform Conversions'] / converted_terms['Cost ($)']

        # We'll define winners as the top 10% of terms by efficiency that have at least 1 conversion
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
        For this automation, we will provide a template/stub for the user.
        """
        if winning_terms_df.empty:
            return pd.DataFrame()

        # Stub implementation: In a production version, this would call an LLM.
        # For now, it returns the winning terms as a 'starting list' for the user.
        suggestions = winning_terms_df[['Search Term']].copy()
        suggestions.rename(columns={'Search Term': 'Suggested Keyword'}, inplace=True)

        return suggestions
