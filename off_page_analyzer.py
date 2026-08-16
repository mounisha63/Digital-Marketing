# EcoCart Off-Page SEO Analyzer

print("=" * 60)
print("        EC0CART OFF-PAGE SEO ANALYZER")
print("=" * 60)

# Sample off-page SEO activities
activities = [
    {
        "activity": "Directory Submission",
        "status": "Completed",
        "count": 5
    },
    {
        "activity": "Social Bookmarking",
        "status": "Completed",
        "count": 5
    },
    {
        "activity": "Business Listing",
        "status": "Completed",
        "count": 3
    },
    {
        "activity": "Profile Creation",
        "status": "Completed",
        "count": 4
    },
    {
        "activity": "Article Submission",
        "status": "Completed",
        "count": 3
    }
]

total = 0

print("\nOFF-PAGE SEO ACTIVITIES")
print("-" * 60)

for activity in activities:

    print("Activity :", activity["activity"])
    print("Status   :", activity["status"])
    print("Count    :", activity["count"])
    print("-" * 60)

    total += activity["count"]

print("\nTOTAL OFF-PAGE ACTIVITIES:", total)

if total >= 15:
    print("OFF-PAGE SEO STATUS: GOOD")
elif total >= 8:
    print("OFF-PAGE SEO STATUS: MODERATE")
else:
    print("OFF-PAGE SEO STATUS: NEEDS IMPROVEMENT")