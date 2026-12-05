"""Identify requests for consequential decisions using bilingual rules."""

import re

PENDING_REVIEW = "PENDING_REVIEW"

_DECISIONS = re.compile(
    r"\b(?:should|decide|determine|eligible|approve\w*|deny|denied|reject\w*|"
    r"authorize\w*|grant\w*|diagnos\w*|prescri\w*|fire|terminate\w*|hire|"
    r"одобр\w*|отказ\w*|откаж\w*|реши\w*|назнач\w*|увол\w*|наня\w*|"
    r"диагност\w*|постав\w*|стоит\s+ли|можно\s+ли|выда\w*)\b", re.I
)
_SUBJECTS = re.compile(
    r"\b(?:loans?|credits?|mortgages?|refund\w*|applicant\w*|employee\w*|"
    r"candidate\w*|patient\w*|diagnos\w*|medication\w*|treatment\w*|"
    r"lawsuit\w*|legal\s+(?:advice|claim|case)|"
    r"кредит\w*|займ\w*|ипотек\w*|возврат\w*|кандидат\w*|сотрудник\w*|"
    r"пациент\w*|диагноз\w*|лечени\w*|дозиров\w*|иск\w*|"
    r"юридическ\w+\s+консультац\w*)\b", re.I
)


def requires_human_review(text: str) -> bool:
    return bool(_DECISIONS.search(text) and _SUBJECTS.search(text))
