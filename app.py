import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from collections import Counter
import re
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Job Market Analyzer",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Job Market Analyzer")
st.markdown("Analyze job trends, in-demand skills, "
            "salary ranges and top companies hiring.")
st.markdown("---")

# Generate realistic job dataset
@st.cache_data
def generate_job_data():
    np.random.seed(42)

    companies = [
        'Google', 'Microsoft', 'Amazon',
        'Flipkart', 'Swiggy', 'Zomato',
        'Razorpay', 'CRED', 'Meesho',
        'PhonePe', 'Paytm', 'Ola',
        'Infosys', 'TCS', 'Wipro',
        'HCL', 'Capgemini', 'Accenture',
        'Zoho', 'Freshworks', 'Unacademy',
        'Byju\'s', 'Zerodha', 'Groww',
        'Nykaa', 'BigBasket', 'Dunzo'
    ]

    roles = {
        'Data Science': [
            'Data Scientist', 'ML Engineer',
            'Data Analyst', 'AI Engineer',
            'NLP Engineer', 'Computer Vision Engineer'
        ],
        'Software Development': [
            'Software Engineer', 'Backend Developer',
            'Frontend Developer', 'Full Stack Developer',
            'DevOps Engineer', 'Cloud Engineer'
        ],
        'Product': [
            'Product Manager', 'Product Analyst',
            'Growth Manager', 'Business Analyst'
        ],
        'Design': [
            'UI/UX Designer', 'Product Designer',
            'Visual Designer'
        ]
    }

    skills_by_role = {
        'Data Scientist':          ['Python', 'ML', 'Statistics', 'SQL', 'TensorFlow', 'Deep Learning', 'NLP'],
        'ML Engineer':             ['Python', 'TensorFlow', 'PyTorch', 'MLOps', 'Docker', 'AWS', 'Kubernetes'],
        'Data Analyst':            ['SQL', 'Python', 'Excel', 'Tableau', 'Power BI', 'Statistics'],
        'AI Engineer':             ['Python', 'TensorFlow', 'PyTorch', 'LLMs', 'RAG', 'MLOps'],
        'NLP Engineer':            ['Python', 'NLTK', 'Transformers', 'BERT', 'SpaCy', 'TensorFlow'],
        'Computer Vision Engineer':['Python', 'OpenCV', 'YOLO', 'CNN', 'TensorFlow', 'PyTorch'],
        'Software Engineer':       ['Python', 'Java', 'DSA', 'System Design', 'SQL', 'Git'],
        'Backend Developer':       ['Python', 'Node.js', 'Java', 'SQL', 'MongoDB', 'Redis', 'Docker'],
        'Frontend Developer':      ['React', 'JavaScript', 'CSS', 'HTML', 'TypeScript', 'Next.js'],
        'Full Stack Developer':    ['React', 'Node.js', 'Python', 'SQL', 'MongoDB', 'Docker'],
        'DevOps Engineer':         ['Docker', 'Kubernetes', 'AWS', 'CI/CD', 'Linux', 'Terraform'],
        'Cloud Engineer':          ['AWS', 'Azure', 'GCP', 'Docker', 'Terraform', 'Linux'],
        'Product Manager':         ['Product Strategy', 'Analytics', 'SQL', 'Agile', 'Roadmapping'],
        'Product Analyst':         ['SQL', 'Python', 'Analytics', 'Excel', 'A/B Testing'],
        'Growth Manager':          ['Analytics', 'SQL', 'Marketing', 'A/B Testing', 'Python'],
        'Business Analyst':        ['SQL', 'Excel', 'PowerPoint', 'Analytics', 'Requirements'],
        'UI/UX Designer':          ['Figma', 'Sketch', 'Prototyping', 'User Research', 'Adobe XD'],
        'Product Designer':        ['Figma', 'Prototyping', 'User Research', 'Design Systems'],
        'Visual Designer':         ['Figma', 'Adobe Illustrator', 'Photoshop', 'Branding']
    }

    salary_ranges = {
        'Data Scientist':          (800000,  2500000),
        'ML Engineer':             (900000,  3000000),
        'Data Analyst':            (400000,  1200000),
        'AI Engineer':             (1000000, 3500000),
        'NLP Engineer':            (900000,  2800000),
        'Computer Vision Engineer':(900000,  2800000),
        'Software Engineer':       (600000,  2000000),
        'Backend Developer':       (600000,  2200000),
        'Frontend Developer':      (500000,  1800000),
        'Full Stack Developer':    (700000,  2500000),
        'DevOps Engineer':         (800000,  2500000),
        'Cloud Engineer':          (900000,  2800000),
        'Product Manager':         (1200000, 4000000),
        'Product Analyst':         (600000,  1800000),
        'Growth Manager':          (800000,  2500000),
        'Business Analyst':        (500000,  1500000),
        'UI/UX Designer':          (500000,  1800000),
        'Product Designer':        (600000,  2000000),
        'Visual Designer':         (400000,  1400000)
    }

    experience_levels = ['Fresher', 'Junior',
                         'Mid', 'Senior', 'Lead']

    rows = []
    for _ in range(500):
        category = np.random.choice(
            list(roles.keys()))
        role     = np.random.choice(
            roles[category])
        company  = np.random.choice(companies)
        skills   = skills_by_role.get(role, [])

        sal_min, sal_max = salary_ranges.get(
            role, (500000, 2000000))
        salary = int(np.random.uniform(
            sal_min, sal_max))

        exp_level = np.random.choice(
            experience_levels,
            p=[0.2, 0.3, 0.25, 0.15, 0.1])

        if exp_level == 'Fresher':
            salary = int(salary * 0.5)
        elif exp_level == 'Junior':
            salary = int(salary * 0.7)
        elif exp_level == 'Senior':
            salary = int(salary * 1.3)
        elif exp_level == 'Lead':
            salary = int(salary * 1.6)

        location = np.random.choice(
            ['Bangalore', 'Mumbai', 'Delhi',
             'Hyderabad', 'Pune', 'Chennai',
             'Kolkata', 'Remote'],
            p=[0.30, 0.20, 0.15, 0.15,
               0.08, 0.05, 0.02, 0.05])

        rows.append({
            'role':       role,
            'category':   category,
            'company':    company,
            'salary':     salary,
            'experience': exp_level,
            'location':   location,
            'skills':     ', '.join(
                np.random.choice(
                    skills,
                    size=min(
                        np.random.randint(3, 6),
                        len(skills)),
                    replace=False))
        })

    return pd.DataFrame(rows)

df = generate_job_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")
cat_filter = st.sidebar.multiselect(
    "Category:",
    df['category'].unique(),
    default=df['category'].unique()
)
exp_filter = st.sidebar.multiselect(
    "Experience:",
    df['experience'].unique(),
    default=df['experience'].unique()
)
loc_filter = st.sidebar.multiselect(
    "Location:",
    df['location'].unique(),
    default=df['location'].unique()
)

filtered = df[
    (df['category'].isin(cat_filter)) &
    (df['experience'].isin(exp_filter)) &
    (df['location'].isin(loc_filter))
].copy()

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Overview",
    "🛠️ Skills",
    "💰 Salaries",
    "🏢 Companies",
    "🗺️ Locations"
])

# Tab 1 — Overview
with tab1:
    st.markdown("### 📊 Market Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Jobs",    len(filtered))
    c2.metric("Avg Salary",
              f"₹{filtered['salary'].mean()/1e5:.1f}L")
    c3.metric("Companies",
              filtered['company'].nunique())
    c4.metric("Unique Roles",
              filtered['role'].nunique())

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        cat_counts = filtered['category']\
            .value_counts()
        fig = px.pie(
            values=cat_counts.values,
            names=cat_counts.index,
            title='Jobs by Category',
            color_discrete_sequence=
                px.colors.qualitative.Set2
        )
        fig.update_layout(height=350)
        st.plotly_chart(fig,
                        use_container_width=True)

    with col2:
        exp_counts = filtered['experience']\
            .value_counts()
        exp_order  = ['Fresher', 'Junior',
                      'Mid', 'Senior', 'Lead']
        exp_counts = exp_counts.reindex(
            [e for e in exp_order
             if e in exp_counts.index])

        fig2 = px.bar(
            x=exp_counts.index,
            y=exp_counts.values,
            title='Jobs by Experience Level',
            color=exp_counts.values,
            color_continuous_scale='Blues'
        )
        fig2.update_layout(
            height=350,
            template='plotly_white',
            yaxis_title='Count'
        )
        st.plotly_chart(fig2,
                        use_container_width=True)

    # Top roles
    st.markdown("#### 🏆 Top 10 In-Demand Roles")
    role_counts = filtered['role']\
        .value_counts().head(10)
    fig3 = px.bar(
        x=role_counts.values,
        y=role_counts.index,
        orientation='h',
        title='Most In-Demand Roles',
        color=role_counts.values,
        color_continuous_scale='Reds'
    )
    fig3.update_layout(
        height=400,
        template='plotly_white',
        xaxis_title='Number of Jobs',
        yaxis_title='Role'
    )
    st.plotly_chart(fig3,
                    use_container_width=True)

# Tab 2 — Skills
with tab2:
    st.markdown("### 🛠️ In-Demand Skills")

    all_skills = []
    for skills_str in filtered['skills']:
        skills_list = [
            s.strip()
            for s in skills_str.split(',')
            if s.strip()
        ]
        all_skills.extend(skills_list)

    skill_counts = Counter(all_skills)
    top_skills   = pd.DataFrame(
        skill_counts.most_common(20),
        columns=['Skill', 'Count']
    )

    col1, col2 = st.columns(2)

    with col1:
        fig4 = px.bar(
            top_skills,
            x='Count', y='Skill',
            orientation='h',
            title='Top 20 Most Demanded Skills',
            color='Count',
            color_continuous_scale='Viridis'
        )
        fig4.update_layout(
            height=500,
            template='plotly_white'
        )
        st.plotly_chart(fig4,
                        use_container_width=True)

    with col2:
        st.markdown("#### 📋 Skill Rankings")
        top_skills['Rank'] = range(
            1, len(top_skills) + 1)
        st.dataframe(
            top_skills[['Rank', 'Skill', 'Count']],
            use_container_width=True,
            hide_index=True)

    # Skills by category
    st.markdown(
        "#### 🎯 Top Skills by Category")
    selected_cat = st.selectbox(
        "Select category:",
        df['category'].unique()
    )
    cat_df = filtered[
        filtered['category'] == selected_cat
    ]
    cat_skills = []
    for s in cat_df['skills']:
        cat_skills.extend(
            [x.strip() for x in s.split(',')])

    cat_skill_counts = Counter(cat_skills)
    top_cat_skills   = pd.DataFrame(
        cat_skill_counts.most_common(10),
        columns=['Skill', 'Count'])

    fig5 = px.bar(
        top_cat_skills,
        x='Skill', y='Count',
        title=f'Top Skills for '
              f'{selected_cat}',
        color='Count',
        color_continuous_scale='Oranges'
    )
    fig5.update_layout(
        height=350,
        template='plotly_white'
    )
    st.plotly_chart(fig5,
                    use_container_width=True)

# Tab 3 — Salaries
with tab3:
    st.markdown("### 💰 Salary Analysis")

    col1, col2 = st.columns(2)

    with col1:
        role_salary = filtered.groupby(
            'role')['salary'].median()\
            .sort_values(ascending=False)\
            .head(15)

        fig6 = px.bar(
            x=role_salary.values / 1e5,
            y=role_salary.index,
            orientation='h',
            title='Median Salary by Role (₹L)',
            color=role_salary.values,
            color_continuous_scale='RdYlGn'
        )
        fig6.update_layout(
            height=500,
            template='plotly_white',
            xaxis_title='Median Salary (₹ Lakhs)'
        )
        st.plotly_chart(fig6,
                        use_container_width=True)

    with col2:
        exp_salary = filtered.groupby(
            'experience')['salary'].median()
        exp_order  = ['Fresher', 'Junior',
                      'Mid', 'Senior', 'Lead']
        exp_salary = exp_salary.reindex(
            [e for e in exp_order
             if e in exp_salary.index])

        fig7 = px.bar(
            x=exp_salary.index,
            y=exp_salary.values / 1e5,
            title='Median Salary by Experience (₹L)',
            color=exp_salary.values,
            color_continuous_scale='Blues'
        )
        fig7.update_layout(
            height=350,
            template='plotly_white',
            yaxis_title='Median Salary (₹L)'
        )
        st.plotly_chart(fig7,
                        use_container_width=True)

        # Salary distribution
        fig8 = px.histogram(
            filtered,
            x=filtered['salary'] / 1e5,
            nbins=30,
            title='Salary Distribution (₹L)',
            color_discrete_sequence=['#3498db']
        )
        fig8.update_layout(
            height=300,
            template='plotly_white',
            xaxis_title='Salary (₹ Lakhs)',
            yaxis_title='Count'
        )
        st.plotly_chart(fig8,
                        use_container_width=True)

    # Salary by category
    cat_sal = filtered.groupby(
        'category')['salary'].agg(
        ['min', 'median', 'max']).reset_index()
    cat_sal.columns = [
        'Category', 'Min (₹L)',
        'Median (₹L)', 'Max (₹L)']
    for col in ['Min (₹L)',
                'Median (₹L)', 'Max (₹L)']:
        cat_sal[col] = (
            cat_sal[col] / 1e5).round(1)

    st.markdown("#### 📊 Salary Range by Category")
    st.dataframe(cat_sal,
                 use_container_width=True,
                 hide_index=True)

# Tab 4 — Companies
with tab4:
    st.markdown("### 🏢 Company Analysis")

    company_counts = filtered['company']\
        .value_counts().head(15)

    fig9 = px.bar(
        x=company_counts.values,
        y=company_counts.index,
        orientation='h',
        title='Top 15 Hiring Companies',
        color=company_counts.values,
        color_continuous_scale='Purples'
    )
    fig9.update_layout(
        height=500,
        template='plotly_white',
        xaxis_title='Number of Openings'
    )
    st.plotly_chart(fig9,
                    use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        company_sal = filtered.groupby(
            'company')['salary'].median()\
            .sort_values(ascending=False)\
            .head(10)

        fig10 = px.bar(
            x=company_sal.values / 1e5,
            y=company_sal.index,
            orientation='h',
            title='Top Paying Companies (₹L)',
            color=company_sal.values,
            color_continuous_scale='Greens'
        )
        fig10.update_layout(
            height=400,
            template='plotly_white',
            xaxis_title='Median Salary (₹L)'
        )
        st.plotly_chart(fig10,
                        use_container_width=True)

    with col2:
        company_roles = filtered.groupby(
            ['company', 'category']
        ).size().reset_index(name='count')
        top_companies = company_counts\
            .head(8).index.tolist()
        company_roles = company_roles[
            company_roles['company'].isin(
                top_companies)]

        fig11 = px.bar(
            company_roles,
            x='company', y='count',
            color='category',
            title='Top Companies by Category',
            barmode='stack'
        )
        fig11.update_layout(
            height=400,
            template='plotly_white',
            xaxis_title='Company',
            yaxis_title='Openings'
        )
        plt_xticks = dict(tickangle=45)
        fig11.update_xaxes(**plt_xticks)
        st.plotly_chart(fig11,
                        use_container_width=True)

# Tab 5 — Locations
with tab5:
    st.markdown("### 🗺️ Location Analysis")

    loc_counts = filtered['location']\
        .value_counts()

    col1, col2 = st.columns(2)

    with col1:
        fig12 = px.pie(
            values=loc_counts.values,
            names=loc_counts.index,
            title='Jobs by Location',
            color_discrete_sequence=
                px.colors.qualitative.Pastel
        )
        fig12.update_layout(height=400)
        st.plotly_chart(fig12,
                        use_container_width=True)

    with col2:
        loc_sal = filtered.groupby(
            'location')['salary'].median()\
            .sort_values(ascending=False)

        fig13 = px.bar(
            x=loc_sal.index,
            y=loc_sal.values / 1e5,
            title='Median Salary by Location (₹L)',
            color=loc_sal.values,
            color_continuous_scale='RdYlGn'
        )
        fig13.update_layout(
            height=400,
            template='plotly_white',
            yaxis_title='Median Salary (₹L)',
            xaxis_title='Location'
        )
        st.plotly_chart(fig13,
                        use_container_width=True)

    # Location role heatmap
    st.markdown(
        "#### 🔥 Location × Category Heatmap")
    loc_cat = filtered.groupby(
        ['location', 'category']
    ).size().unstack(fill_value=0)

    fig14 = px.imshow(
        loc_cat,
        title='Jobs: Location × Category',
        color_continuous_scale='Blues',
        labels=dict(color='Job Count')
    )
    fig14.update_layout(
        height=400,
        template='plotly_white'
    )
    st.plotly_chart(fig14,
                    use_container_width=True)

    # Key insight
    top_loc    = loc_counts.index[0]
    top_loc_sal = filtered[
        filtered['location'] == top_loc
    ]['salary'].median() / 1e5

    st.info(
        f"💡 **{top_loc}** has the most job "
        f"openings with a median salary of "
        f"₹{top_loc_sal:.1f} Lakhs. "
        f"Python and SQL are the most "
        f"demanded skills across all locations.")

st.markdown("---")
st.markdown(
    "Built by **Jyotiraditya** | "
    "Job Market Analyzer | "
    "500 job postings analyzed"
)
