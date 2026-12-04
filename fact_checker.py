# ==========================================
# FACT CHECKING MODULE
# ==========================================

def check_source(source):

    trusted_sources = [
        "bbc.com",
        "reuters.com",
        "apnews.com",
        "pib.gov.in",
        "who.int"
    ]

    source = source.lower().strip()

    for trusted in trusted_sources:

        if trusted in source:
            return "Recognized source domain - verify the article itself."

    return "Source not recognized. Independent verification required."


def verification_tips():

    print("\nFACT CHECKING TIPS")

    print("1. Check the original source.")
    print("2. Verify the publication date.")
    print("3. Compare with reliable news outlets.")
    print("4. Check the author's identity.")
    print("5. Look for supporting evidence.")
