def growth_score(new_jobs, velocity, gtm_roles):
    score = 0
    score += 2 * new_jobs
    score += 20 * velocity

    if gtm_roles >= 3:
        score += 10

    return round(score, 1)
