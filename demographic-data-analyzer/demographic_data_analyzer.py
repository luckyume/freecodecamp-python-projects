import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('adult.data.csv')

    # Helper: share of rows (as a percentage) where a condition is True
    def percent(mask):
        return round(float(mask.mean()) * 100, 1)

    is_rich = df['salary'] == '>50K'

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = df['race'].value_counts()

    # What is the average age of men?
    average_age_men = round(float(df.loc[df['sex'] == 'Male', 'age'].mean()), 1)

    # What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = percent(df['education'] == 'Bachelors')

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    advanced = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education = df[advanced]
    lower_education = df[~advanced]

    # percentage with salary >50K
    higher_education_rich = percent(higher_education['salary'] == '>50K')
    lower_education_rich = percent(lower_education['salary'] == '>50K')

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = int(df['hours-per-week'].min())

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    num_min_workers = df[df['hours-per-week'] == min_work_hours]

    rich_percentage = percent(num_min_workers['salary'] == '>50K')

    # What country has the highest percentage of people that earn >50K?
    # (share of rich people among everyone from each country)
    rich_share_by_country = is_rich.groupby(df['native-country']).mean() * 100
    highest_earning_country = rich_share_by_country.idxmax()
    highest_earning_country_percentage = round(float(rich_share_by_country.max()), 1)

    # Identify the most popular occupation for those who earn >50K in India.
    rich_in_india = df[(df['native-country'] == 'India') & is_rich]
    top_IN_occupation = rich_in_india['occupation'].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
