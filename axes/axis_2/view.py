"""Streamlit presentation for Simon's tools axis."""
import textwrap
import matplotlib.pyplot as plt
import streamlit as st
from src.ui import draw_frequency, question_note, population_caption, MINIMUM_ANSWERS, scope_text
from axes.axis_2.analysis import (
    USED, WANTED, VENDORS, tool_ranking, paired_comparison,
    tool_count_distribution, selected_tool_details,
)


def draw_paired(frame, table, n, top_n):
    caption = population_caption(frame, n, 'Axis 2 · Both lists answered',
        'Used: past year. Wanted: next six months. Same base; descriptive difference, not growth.')
    if n < MINIMUM_ANSWERS:
        st.warning(f'Comparison hidden: {n} paired answers; minimum {MINIMUM_ANSWERS}.')
        st.caption(caption)
        return
    shown = table.head(top_n).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, max(4, len(shown) * .7 + 1)))
    positions = list(range(len(shown)))
    ax.barh([p-.18 for p in positions], shown.used_pct, height=.34, label='Used — past year', color='#226B80')
    ax.barh([p+.18 for p in positions], shown.wanted_pct, height=.34, label='Wanted — next six months', color='#DF865C')
    ax.set_yticks(positions, shown.answer)
    ax.set(xlim=(0, 120), xlabel='Share of respondents who answered both lists (%)', title='Used and wanted: same respondents')
    for p, row in zip(positions, shown.itertuples()):
        ax.text(row.used_pct+1, p-.18, f'{row.used_pct:.1f}% (n={row.used_n})', va='center', fontsize=8)
        ax.text(row.wanted_pct+1, p+.18, f'{row.wanted_pct:.1f}% (n={row.wanted_n})', va='center', fontsize=8)
    ax.legend(loc='lower right', fontsize=8)
    ax.spines[['top','right']].set_visible(False)
    fig.text(.02,.01,textwrap.fill(caption,125),fontsize=8,va='bottom')
    fig.tight_layout(rect=(0,.2,1,1))
    st.pyplot(fig)
    plt.close(fig)
    st.caption(caption)
    st.dataframe(table.rename(columns={'answer':'Assistant','used_n':'Used (n)','used_pct':'Used (%)','wanted_n':'Wanted (n)','wanted_pct':'Wanted (%)','difference_points':'Descriptive difference (points)'}), hide_index=True, width='stretch')
    exported = table.assign(survey_year=2026, population=scope_text(), selected_n=len(frame),
        paired_answer_n=n, past_window='Past year', wanted_window='Next 6 months',
        source='Stack Overflow Developer Survey 2026 (ODbL 1.0)')
    st.download_button('Download comparison (CSV)', exported.to_csv(index=False).encode('utf-8-sig'),
        file_name='axis_2_comparison_2026.csv', mime='text/csv', key='axis_2_download')
    st.caption(caption + ' The CSV contains aggregate results only. This caption accompanies the download.')


def render(population):
    st.title('Axis 2 — AI assistants used and wanted')
    st.write('Which assistants should a DINUM pilot examine, based on reported use and preferences?')
    st.caption('Simon · 2026 survey · France · coding as the primary part of the job. Voluntary respondents from all sectors; no representativeness of DINUM staff.')
    with st.container(border=True):
        top_choice = st.selectbox('Number of tools shown', ['5','10','All'], index=1, key='axis_2_top_n')
        basis = st.radio('Basis for both rankings', ['Each answered field','Both lists answered'], horizontal=True, key='axis_2_basis')
    top_n = 100 if top_choice == 'All' else int(top_choice)
    paired_table, paired_n = paired_comparison(population)
    if basis == 'Both lists answered':
        from src.analysis.common import valid_answers
        frame = population.loc[valid_answers(population,USED) & valid_answers(population,WANTED)]
    else:
        frame = population
    used, used_n = tool_ranking(frame, USED)
    wanted, wanted_n = tool_ranking(frame, WANTED)
    cols = st.columns(3)
    for col, title, count in zip(cols, ['Filtered population','Used list answered','Wanted list answered'],[len(population),used_n,wanted_n]):
        col.metric(title,count)
    st.caption(f'2026 · France · coding as the primary part of the job · filtered population: {len(population)}; selected base: {len(frame)}. Empty lists in this base: used {len(frame)-used_n}, wanted {len(frame)-wanted_n}.')
    st.info('Wanted tools are not planned purchases. The time windows and responses differ: these results measure neither growth, churn, nor tool quality.')
    scope = 'Axis 2 · ' + basis
    if used_n >= MINIMUM_ANSWERS and wanted_n >= MINIMUM_ANSWERS and not used.empty and not wanted.empty:
        st.write(f"In the displayed selection, **{used.iloc[0]['answer']}** ranks first for reported use ({int(used.iloc[0]['respondents'])}/{used_n}); **{wanted.iloc[0]['answer']}** ranks first among wanted tools ({int(wanted.iloc[0]['respondents'])}/{wanted_n}).")
    st.subheader('1. Assistants used during the past year')
    draw_frequency(population,used,used_n,'Assistants used during the past year',scope,top_n)
    question_note(USED,multiple=True)
    st.subheader('2. Assistants wanted for the next six months')
    draw_frequency(population,wanted,wanted_n,'Assistants wanted for the next six months',scope,top_n)
    question_note(WANTED,multiple=True)
    st.subheader('3. Check the comparison on the same base')
    st.write('Only people who answered both lists are included here. This reduces differences in base composition without correcting the survey selection bias.')
    draw_paired(population,paired_table,paired_n,top_n)
    if not paired_table.empty:
        tool = st.selectbox('Examine an assistant', sorted(paired_table.answer.tolist()),key='axis_2_tool')
        details = selected_tool_details(population,tool)
        if paired_n >= MINIMUM_ANSWERS:
            st.write(f"Among {paired_n} respondents who answered both lists, {details['used_n']} selected {tool} for past use, {details['wanted_n']} wanted it, and {details['both_n']} selected it in both lists. Not selecting a tool does not prove rejection.")
            st.caption(population_caption(population,paired_n,f'Axis 2 · Assistant: {tool} · Both lists answered'))
    st.subheader('4. One or more assistants during the year?')
    counts, count_n = tool_count_distribution(population)
    draw_frequency(population,counts,count_n,'Number of distinct assistants reported during the year','Axis 2 · Used list answered',4)
    st.caption('An empty field remains unknown. Several tools over one year do not prove simultaneous use.')
    with st.expander('Additional view: model providers used at work'):
        vendors, vendor_n = tool_ranking(population,VENDORS)
        draw_frequency(population,vendors,vendor_n,'Model providers used at work during the past year','Axis 2 · Providers, not assistants',top_n)
        question_note(VENDORS,multiple=True)
        st.write('Model providers and assistants are two distinct categories. These answers do not establish a technical link between an assistant and a provider.')
    with st.expander('Method and limitations'):
        st.write('Each person counts once per choice. Multiple-choice percentages can exceed 100% in total. Empty fields remain unknown. Charts are hidden below 20 answers; this threshold does not guarantee representativeness. Role and experience filters are shared across the application. No 2025 comparison is enabled.')
        st.write('The pilot can examine the most frequently cited tools and then evaluate them against actual needs. This survey does not measure their performance, security, cost, or compliance with DINUM requirements.')
    st.caption('Source: Stack Overflow Developer Survey 2026 · ODbL 1.0 data · DbCL 1.0 contents.')
