"""Part 2 of the bank: case studies with their suggested answers."""

FUNDING_WAYS = [
    ("Personal savings", ["Using your own money that you saved to start the app."]),
    ("Friends and family", ["Asking people close to you (like parents, brothers, sisters, or friends) to lend you money."]),
    ("Angel investors", ["Rich people who give money to new businesses in exchange for owning a small part of the company."]),
    ("Venture capitalists (VCs)", ["Professional money lenders who give lots of money to businesses they think will grow big and make profits."]),
    ("Crowdfunding platforms", ["Asking many people online (through websites like Kickstarter) to give small amounts of money to support your idea."]),
    ("Bank loans", ["Borrowing money from a bank and promising to pay it back with extra money (interest) over time."]),
    ("Grants", ["Free money given by governments or helpful organizations that you don't have to pay back."]),
]

CASES = [
    dict(
        title="Farmers' crop-selling app", topic="Funding", icon="🌾",
        scenario="We want to start a new mobile app that helps small farmers in Egypt sell their crops directly to "
                 "customers. The app will allow farmers to list their products, let customers place orders from their "
                 "phones, and arrange home delivery in major cities.",
        tasks=["List different ways to fund this startup project.", "Pick the best way(s) from your view. Why?"],
        listing=("Ways to get money", FUNDING_WAYS),
        best="Grants + Crowdfunding + Angel investors",
        why=[
            ("Grants", ["Governments and organizations in Egypt truly want to support farmers and agriculture, so this project fits what they like to fund.",
                        "You keep all your money and still own your complete company."]),
            ("Crowdfunding", ["Many everyday people want to help when they learn about an idea that supports small local farmers.",
                              "It helps you understand if customers and farmers really want the app before you spend lots of time and money.",
                              "These early supporters become your best helpers who will tell everyone about your app."]),
            ("Angel investors", ["They have started companies before, so they can give you helpful advice that really works.",
                                 "When they see a startup trying to help farmers and local communities, they often care about the mission in a personal way.",
                                 "They can open doors to other important people (like agriculture experts or delivery partners) who can help the project grow."]),
        ]),
    dict(
        title="Smart delivery app", topic="Funding", icon="🚚",
        scenario="We want to create a new delivery app that uses smart computer programs to make deliveries faster and "
                 "cheaper. The app will help people in small towns and far-away places that big delivery companies "
                 "don't serve well.",
        tasks=["List different ways to get money for this startup project (explain each one in simple words).",
               "Pick the best way(s) from your view and explain why."],
        listing=("Ways to get money (same list as case 1)", FUNDING_WAYS),
        best="Personal savings + Friends and family + Venture capitalists",
        why=[
            ("Personal savings", ["Perfect for building the first basic app version.",
                                  "The entrepreneur keeps full control and doesn't owe anyone money.",
                                  "Shows people that the founder really believes in the idea when using personal money."]),
            ("Friends and family", ["These people already trust the entrepreneur and want to see them succeed.",
                                    "They won't rush the founder to pay back money quickly.",
                                    "The entrepreneur can get better deals because they care about them personally.",
                                    "Much faster than waiting for banks to approve loans."]),
            ("Venture capitalists", ["After the app proves it works, VCs can give lots of money to grow bigger.",
                                     "They bring smart business advice and helpful connections.",
                                     "Having VC support makes other people take the company more seriously.",
                                     "They share the business risks with the entrepreneur, so they don't face all the pressure alone."]),
        ]),
    dict(
        title="AI-powered cooking app", topic="Digital marketing", icon="🍳",
        scenario="We want to launch a new AI-powered cooking app that helps people prepare delicious meals at home. The "
                 "app will use the phone camera to scan the ingredients available in the user's kitchen, suggest "
                 "creative recipes based on what is in the fridge, show step-by-step video instructions with a virtual "
                 "chef, and order any missing ingredients from nearby stores. We want to reach busy families who don't "
                 "have time to plan meals.",
        tasks=["List the digital marketing methods that can help this cooking app (explain each one in simple words).",
               "From your point of view, which digital marketing methods are the best? Explain why."],
        listing=("Digital marketing methods", [
            ("Search Engine Optimization (SEO)", ["Making the website show up higher when people search on Google.",
                                                  "This helps more people find the website without paying for ads."]),
            ("Search Engine Marketing (SEM)", ["Paying for ads that show up when people search online.",
                                               "The ad appears at the top of search results when people look for cooking apps."]),
            ("Content marketing", ["Creating helpful content like blog posts, videos, and pictures."]),
            ("Social media marketing", ["Using apps like Instagram, TikTok, and Facebook to connect with customers."]),
        ]),
        best="Content marketing + Social media marketing + SEO",
        why=[
            ("Content marketing", ["People love to watch and share short recipe videos and cooking tips with friends and family.",
                                   "It shows that the app really understands cooking and makes daily meals easy."]),
            ("Social media marketing", ["Busy families spend lots of time on Instagram, TikTok, and Facebook.",
                                        "Quick \"what's in your fridge\" recipe videos get many likes and shares, spreading the app fast."]),
            ("Search Engine Optimization (SEO)", ["When people search for \"easy dinner ideas\" or \"what to cook with my ingredients\", the app will show up first.",
                                                  "People trust apps that appear at the top of Google search results.",
                                                  "It builds long-term success without ongoing ad costs."]),
        ]),
    dict(
        title="Smart vending machine for hot Egyptian meals", topic="Traditional marketing", icon="🍲",
        scenario="We want to launch a smart vending machine service that prepares fresh hot Egyptian meals (such as "
                 "koshary, foul, and ta'meya) on the spot in office buildings and metro stations in Cairo. Customers "
                 "will order through a touchscreen, pay with their phones, and receive their freshly cooked meal within "
                 "90 seconds, with full nutrition information shown on the screen. We want to become the favorite "
                 "quick-meal solution for busy workers in the city.",
        tasks=["List the traditional marketing methods that can help this vending machine service.",
               "From your point of view, which traditional marketing methods are the best? Explain why."],
        listing=("Traditional marketing methods", [
            ("Print media", ["Posters: putting posters right next to the machines and in office lobbies and metro stations, showing the meals and prices.",
                             "Flyers: giving colorful papers with the menu (and a QR code) to people passing by."]),
            ("Public relations", ["Press releases: telling local newspapers and media about the new healthy quick-meal machine.",
                                  "Media relations: being friends with local writers so they write good things about the service."]),
            ("Events", ["Demo / tasting days: setting up free tasting days in office buildings and metro stations so people try the meals.",
                        "Sponsorships: supporting local events or office activities and putting the brand name there."]),
            ("Networking and referrals", ["Networking: partnering with building managers and company offices to place the machines.",
                                          "Referrals: asking happy workers to tell their coworkers, and giving a free meal for bringing new customers."]),
            ("Loyalty programs", ["Point systems: a stamp or points for each meal; after several meals, one free.",
                                  "Special member benefits: discounts for daily and regular users."]),
            ("After-sales service", ["Getting feedback: a quick feedback screen on the machine to ask customers what they think and how to improve the meals."]),
        ]),
        best="Print media + Events + Loyalty programs",
        why=[
            ("Print media", ["People discover the machine where they walk, so posters and flyers at offices and metro stations reach them at the right place and time.",
                             "It clearly shows busy workers the menu, the price, and how fast they get their meal."]),
            ("Events", ["Free tasting days let busy workers try the food first and trust an unmanned machine.",
                        "Demos at offices and metro stations create strong awareness at launch and make people remember the brand."]),
            ("Loyalty programs", ["Busy workers buy meals almost every day, so points and free-meal rewards make them come back instead of choosing another option.",
                                  "Simple stamp cards are easy to understand and fun to collect, building a daily habit."]),
        ]),
    dict(
        title="Campus scooter rental", topic="Traditional marketing", icon="🛴",
        scenario="We want to launch a scooter rental service (like RABBIT) at EJUST (Egypt-Japan University of Science "
                 "and Technology). The service will help students and staff move quickly between campus buildings and "
                 "dorms. We want to become the favorite transportation solution for the university community.",
        tasks=["List the traditional marketing methods that can help this scooter service.",
               "Pick the best traditional marketing methods from your view. Why?"],
        listing=("Traditional marketing methods", [
            ("Print media", ["Flyers at campus entrances and dormitories with QR codes.", "Posters showing scooter locations around campus buildings."]),
            ("Public relations", ["Press releases announcing the service through university channels."]),
            ("Events", ["Setting up booths at orientation days and student activities.", "Sponsoring university sports teams and festivals."]),
            ("Networking and referrals", ["Partnering with student unions and departments.", "Referral program giving free ride credits for bringing new users."]),
            ("Loyalty programs", ["Point systems for each ride, redeemable for free minutes.", "Semester passes at discounted rates for frequent users."]),
            ("After-sales service", ["Feedback surveys at scooter stations."]),
        ]),
        best="Events + Networking and referrals + Loyalty programs",
        why=[
            ("Events", ["Orientation days reach all new students at once.", "Demo days let students try scooters for free before committing.",
                        "Sponsoring sports events creates strong brand awareness."]),
            ("Networking and referrals", ["Students trust their peers more than advertisements.", "Word-of-mouth spreads fast in the campus community.",
                                          "Student ambassadors authentically promote the service."]),
            ("Loyalty programs", ["Students use campus daily, encouraging repeat usage.", "Semester passes appeal to student budgets.",
                                  "Point systems make usage fun and competitive."]),
        ]),
]
