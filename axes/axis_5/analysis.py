"""Question-specific summaries for training and support, without Streamlit."""

from src.analysis.common import frequency_table
from src.population import EXPERIENCE_LABELS

AT_WORK = ("Yes, at work", "Yes, both on my own and at work")
LEARNED = ("Yes, on my own", *AT_WORK)
LEARNING_CONTEXTS = (*LEARNED, "No")

COHORTS = ("0–5 years", "6–80 years")
EXPERIENCE_COHORT = {
    **dict.fromkeys(EXPERIENCE_LABELS[:2], COHORTS[0]),
    **dict.fromkeys(EXPERIENCE_LABELS[2:], COHORTS[1]),
}


def learning_context(population):
    """Summarise the four known LearnAI categories and both learning totals."""
    known = population.loc[population["LearnAI"].isin(LEARNING_CONTEXTS)]
    table, answered = frequency_table(known, "LearnAI")
    learned = int(known["LearnAI"].isin(LEARNED).sum())
    at_work = int(known["LearnAI"].isin(AT_WORK).sum())
    return table, answered, learned, at_work


def learning_methods(population):
    """Count reported methods among learners with a follow-up answer."""
    learners = population.loc[population["LearnAI"].isin(LEARNED)]
    return frequency_table(learners, "LearnAIHow", multiple=True)


def adoption_priorities(population):
    """Use all known AIAdopt answers in the selected population."""
    return frequency_table(population, "AIAdopt", multiple=True)


def work_learning_by_experience(population):
    """Compare known LearnAI answers within each known experience cohort."""
    known = population.loc[population["LearnAI"].isin(LEARNING_CONTEXTS)]
    cohorts = known["experience_group"].astype("string").map(EXPERIENCE_COHORT)
    comparison = (
        known.assign(cohort=cohorts, learned_at_work=known["LearnAI"].isin(AT_WORK))
        .groupby("cohort")["learned_at_work"]
        .agg(at_work="sum", answered="size")
        .reindex(COHORTS, fill_value=0)
        .rename_axis("experience")
        .reset_index()
    )
    denominator = comparison["answered"]
    comparison["share_pct"] = comparison["at_work"].div(denominator.where(denominator.gt(0))) * 100
    return comparison, int(cohorts.isna().sum())
