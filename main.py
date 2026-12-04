print("FAKE NEWS AND MISINFORMATION")

news = input("Enter News: ")

suspicious_words = [
    "shocking",
    "miracle",
    "secret",
    "guaranteed",
    "share immediately"
]

found = []

for word in suspicious_words:
    if word in news.lower():
        found.append(word)

if found:
    print("Suspicious words:", found)
    print("Result: Needs verification")
else:
    print("No suspicious words detected")
    print("Result: Fact checking required")
