# config.py  (uploaded to GitHub)
from pathlib import Path

# Folders inside the repository
REPO_DIR        = Path(__file__).parent                # the repository folder
DATA_RAW        = REPO_DIR / "data" / "raw"          # PISA files go here (not uploaded)
DATA_PROCESSED  = REPO_DIR / "data" / "processed"    # created by the notebooks (not uploaded)
DATA_EXTERNAL   = REPO_DIR / "data" / "external"
RESULTS_TABLES  = REPO_DIR / "results" / "tables"
RESULTS_FIGURES = REPO_DIR / "results" / "figures"

# Raw PISA files
STUDENT_FILE = DATA_RAW / "CY09_MS_STU_PUF" / "CY09_MS_STU_PUF.sav"
LDW_FILE     = DATA_RAW / "CY09_MS_LDW_PUF" / "CY09_MS_LDW_20260806.sav"
SCHOOL_FILE  = DATA_RAW / "CY09_MS_SCH_PUF" / "CY09_MS_SCH_PUF.sav"

# Raw external files
EDU_EXP_GDP        = DATA_EXTERNAL / "EDU_EXP_GDP_download.csv"
GDP_PC_PPS         = DATA_EXTERNAL / "GDP_PC_PPS_download.csv"
BROADBAND_100MBPS  = DATA_EXTERNAL / "BROADBAND_100MBPS_download.csv"
DIGSKILLS_BASIC    = DATA_EXTERNAL / "DIGSKILLS_BASIC_download.csv"
ICT_SPECIALISTS    = DATA_EXTERNAL / "ICT_SPECIALISTS_download.csv"
AIC_PC_PPS         = DATA_EXTERNAL / "AIC_PC_PPS_download.csv"
EDU_EXP_TOT        = DATA_EXTERNAL / "EDU_EXP_TOT_download.csv"

# EU-27 minus Cyprus (Cyprus took part but is not in the public-use files)
EU26 = ["AUT", "BEL", "BGR", "HRV", "CZE", "DNK", "EST", "FIN", "FRA", "DEU",
        "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL",
        "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]

EXCLUDED_COUNTRIES = ["LUX", "MLT"] # school IDs suppressed