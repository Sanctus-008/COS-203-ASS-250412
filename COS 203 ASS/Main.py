from Info import get_name
from Info import get_score
from Logic import check_pass
from Result import display_result

name = get_name()
score = get_score()
result = check_pass(score)
display_result(name, result)
