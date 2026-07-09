class DaaraException(RuntimeError):
    """Exception de base de l'application."""
    pass


# =========================
# MAITRE
# =========================

class MaitreIntrouvableException(DaaraException):
    def __init__(self, matricule):
        super().__init__(
            f"Aucun maître trouvé avec le matricule : {matricule}"
        )


class MaitreDejaExistantException(DaaraException):
    def __init__(self, matricule):
        super().__init__(
            f"Le maître '{matricule}' existe déjà."
        )


# =========================
# CLASSE
# =========================

class ClasseIntrouvableException(DaaraException):
    def __init__(self, code):
        super().__init__(
            f"Aucune classe trouvée avec le code : {code}"
        )


class ClasseDejaExistanteException(DaaraException):
    def __init__(self, code):
        super().__init__(
            f"La classe '{code}' existe déjà."
        )


# =========================
# TALIBE
# =========================

class TalibeIntrouvableException(DaaraException):
    def __init__(self, matricule):
        super().__init__(
            f"Aucun talibé trouvé avec le matricule : {matricule}"
        )


class TalibeDejaExistantException(DaaraException):
    def __init__(self, matricule):
        super().__init__(
            f"Le talibé '{matricule}' existe déjà."
        )


# =========================
# PROGRESSION
# =========================

class ProgressionIntrouvableException(DaaraException):
    def __init__(self, identifiant):
        super().__init__(
            f"Aucune progression trouvée avec l'identifiant : {identifiant}"
        )


class ProgressionInvalideException(DaaraException):
    def __init__(self, message):
        super().__init__(message)


# =========================
# SUPPRESSION
# =========================

class SuppressionImpossibleException(DaaraException):
    def __init__(self, message):
        super().__init__(message)