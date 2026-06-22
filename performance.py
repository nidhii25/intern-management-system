from decorators import log_performance

@log_performance
def calculate_performance(attendance, project, assessment):

    score = (
        attendance * 0.3 +
        project * 0.4 +
        assessment * 0.3
    )

    return round(score, 2)