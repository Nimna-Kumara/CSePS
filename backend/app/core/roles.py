from enum import Enum


class Role(str, Enum):

    ADMIN = "admin"

    BIDDER = "bidder"

    EVALUATOR = "evaluator"

    TRUSTEE = "trustee"

    AUDITOR = "auditor"