emails=["alice@gmail.com",
        "bob@yahoo.com",
        "carol@gmail",
        "david@outlook.com"]
domains=[email.split("@")[1] for email in emails]
unique_domains=set(domains)
print("Unique Domains:",unique_domains)