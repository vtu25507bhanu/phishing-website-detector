cat > generate_dataset.py << 'EOF'
import csv
import random

legit_domains = [
    "google.com","github.com","wikipedia.org","amazon.com","microsoft.com","apple.com",
    "netflix.com","linkedin.com","stackoverflow.com","reddit.com","nytimes.com","bbc.com",
    "spotify.com","adobe.com","dropbox.com","salesforce.com","twitter.com","instagram.com",
    "yahoo.com","quora.com","facebook.com","whatsapp.com","paypal.com","ebay.com","walmart.com",
    "target.com","bestbuy.com","costco.com","chase.com","bankofamerica.com","wellsfargo.com",
    "citibank.com","hdfcbank.com","icicibank.com","sbi.co.in","irctc.co.in","flipkart.com",
    "myntra.com","zomato.com","swiggy.com","paytm.com","phonepe.com","hotstar.com","primevideo.com",
    "youtube.com","gmail.com","outlook.com","office.com","zoom.us","slack.com","notion.so",
    "trello.com","figma.com","canva.com","medium.com","quizlet.com","coursera.org","udemy.com",
    "khanacademy.org","edx.org","nasa.gov","who.int","un.org","gov.uk","irs.gov","cdc.gov",
    "wordpress.com","wix.com","shopify.com","squarespace.com","godaddy.com","cloudflare.com",
    "digitalocean.com","heroku.com","render.com","railway.app","vercel.com","netlify.com",
    "atlassian.com","asana.com","monday.com","airbnb.com","booking.com","expedia.com",
    "uber.com","lyft.com","doordash.com","grubhub.com","tesla.com","samsung.com","sony.com",
    "lg.com","dell.com","hp.com","lenovo.com","intel.com","nvidia.com","amd.com","ibm.com",
    "oracle.com","sap.com","cisco.com","vmware.com","redhat.com"
]

legit_paths = [
    "", "/login", "/account", "/account/settings", "/dashboard", "/products",
    "/search?q=shoes", "/help", "/support", "/about", "/contact", "/blog",
    "/checkout", "/cart", "/profile", "/orders", "/subscribe"
]

phishing_base_words = [
    "paypal","amazon","apple","netflix","microsoft","facebook","instagram","google",
    "bankofamerica","wellsfargo","chase","hdfc","icici","sbi","irctc","flipkart",
    "myntra","paytm","phonepe","whatsapp","linkedin","yahoo","outlook","office365",
    "irs","gov","dhl","fedex","ups","usps","dropbox","adobe","zoom","spotify","ebay"
]

phishing_action_words = [
    "login","verify","secure","update","confirm","account-check","billing-alert",
    "support-alert","security-check","password-reset","suspended-account",
    "unlock-account","refund","reward","gift-claim","identity-confirm","alert",
    "signin-update","help-center","reactivate"
]

suspicious_tlds = [".xyz",".info",".top",".tk",".ml",".ga",".cn",".ru",".click",".loan",".gq"]

phishing_query_suffixes = [
    "", "?id=12345&token=abcd", "/login.php", "/secure/verify", "/index.html?ref=email",
    "/confirm-identity", "@account", "/update-info.php"
]

def random_ip():
    return f"{random.randint(1,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

rows = [("url", "label")]

# ---- Legitimate URLs (~500) ----
for domain in legit_domains:
    for path in random.sample(legit_paths, k=min(5, len(legit_paths))):
        scheme = "https://www." if random.random() > 0.4 else "https://"
        rows.append((f"{scheme}{domain}{path}", 0))

# ---- Phishing URLs (~500) ----
count = 0
while count < 500:
    brand = random.choice(phishing_base_words)
    action = random.choice(phishing_action_words)
    style = random.random()

    if style < 0.3:
        domain = f"{brand}-{action}.{random.choice(suspicious_tlds).strip('.')}"
        url = f"http://{domain}{random.choice(phishing_query_suffixes)}"
    elif style < 0.55:
        url = f"http://{random_ip()}/{brand}/{action}"
    elif style < 0.75:
        domain = f"{brand}{random.choice(suspicious_tlds)}"
        url = f"http://secure-{domain}{random.choice(phishing_query_suffixes)}"
    else:
        domain = f"{brand}-{action}-{random.randint(100,999)}.com"
        url = f"http://{domain}{random.choice(phishing_query_suffixes)}"

    rows.append((url, 1))
    count += 1

random.shuffle(rows[1:])

with open("data/phishing.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"Generated {len(rows)-1} rows into data/phishing.csv")
EOF