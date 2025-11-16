# Configuration globale pour les chronomètres
# a adapter en fonction de la résolution de l'écran

class Config:
    # Paramètres de l'interface
    GEOMETRY = "500x800"
    BUTTON_WIDTH = 20
    BUTTON_HEIGHT = 2
    BUTTON_FONT = ("Helvetica", 15)
    TEXT_FONT = ("Helvetica", 18)
    
    # Chemins des fichiers
    PATH_XLSX_GC = "resultats_grande_course.xlsx"
    PATH_XLSX_PC = "resultats_petite_course.xlsx"

    @classmethod
    def get_config(cls):
        return {
            "geometry": cls.GEOMETRY,
            "button_width": cls.BUTTON_WIDTH,
            "button_height": cls.BUTTON_HEIGHT,
            "button_font": cls.BUTTON_FONT,
            "text_font": cls.TEXT_FONT,
            "path_xlsx_gc": cls.PATH_XLSX_GC,
            "path_xlsx_pc": cls.PATH_XLSX_PC
        } 