import requests
import random
import time

BASE_URL = "http://localhost:8080"

# Example data
cities = ["Berlin", "Hamburg", "Munich", "Cologne", "Stuttgart"]
bios = ["Experienced mentor in tech", "Career guide", "Startup coach", "Health mentor", "Life mentor"]

mentors = [
    {
        "name": "Nomusa Ndlela",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/zKzF7MWJatLpR5P/download",
        "score": 4.5,
        "birth_date": "1997-09-26", 
        "bio": """
            Sawubona! Mein Name ist Nomusa Ndlela und ich bin in Kapstadt geboren und aufgewachsen. Ich bin 33 Jahre alt und ich liebe es, dir meine wunderschöne Stadt aus meiner Perspektive zu zeigen. Ich bin ein leidenschaftlicher Local Mentor, die es liebt, anderen Menschen die verschiedenen Kulturen, Geschichten und kulinarischen Genüsse von Kapstadt zu näherzubringen.

            Als Tochter eines Zulu-Stammes und einer Xhosa-Mutter wuchs ich in einem multikulturellen Umfeld auf und erhielt früh eine tiefere Perspektive auf die Geschichte und Kultur meiner Heimatstadt. Ich bin stolz darauf, dich mit auf eine Reise durch die Stadt zu nehmen und dir die kulturellen und historischen Hintergründe der verschiedenen Stadtteile zu zeigen. Hierfür biete ich Stadtführungen an. Sprich mich nach deiner Buchung bei Stay Safe & Brave gern darauf an!

            Neben meiner Tätigkeit als Local Mentor engagiere ich mich in der Gemeinde und setze mich für die Förderung von Bildung und sozialen Themen ein. In meiner Freizeit treffe ich mich gerne mit Freunden und Familie, probiere neue Restaurants und koche traditionelle Gerichte meiner Kultur.

            Ich bin eine offene und freundliche Person und ich freue mich darauf, dich kennenzulernen! Ich bin sicher, dass ich dir einige der versteckten Perlen der Stadt zeigen kann, die in keinem Reiseführer zu finden sind. Willkommen in Kapstadt!
        """,
        "languages": ["xhosa", "afrikaans", "english"],
        "hobbies": ["cooking", "traveling", "photography"],
        "location": "capetown"
    },
    {
        "name": "Peter van Zyl",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/nAYqHcmd6zFeG5Y/download",
        "score": 4.5,
        "birth_date": "1984-06-18",
        "bio": """
            Hallo, mein Name ist Pieter van Zyl und ich bin ein waschechter Kapstädter! Ich bin 46 Jahre alt und liebe es, Menschen meine wunderschöne Stadt zu zeigen. Ich bin ein offener und freundlicher Mensch, der gerne Zeit mit anderen verbringt und neue Menschen kennenlernt.

            Meine Leidenschaft für Kapstadt begann schon in meiner Kindheit, als ich mit meinen Eltern durch die Stadt spazierte und all die verschiedenen Kulturen und Geschichten kennenlernte. Mit den Jahren habe ich mir ein umfangreiches Wissen über die Geschichte, die Kultur und die Politik von Kapstadt angeeignet.

            Als Local Mentor zeige ich dir nicht nur die touristischen Sehenswürdigkeiten, sondern auch die weniger bekannten Orte und Geschichten der Stadt. Ich möchte, dass du Kapstadt so erlebst, wie ich es tue – als eine Stadt voller Vielfalt, Schönheit und Geschichte.

            In meiner Freizeit gehe ich gerne wandern oder surfe an den Stränden von Kapstadt. Die Natur und das Meer sind für mich eine Quelle der Ruhe und Entspannung. Ich bin ein Mann mit vielen Facetten, aber meine Liebe zu Kapstadt ist wohl das, was mich am meisten auszeichnet. Auf dem Foto ist übrigens meine Tochter Luisa zu sehen – mein größter Schatz!
        """,
        "languages": ["afrikaans", "english", "german"],
        "hobbies": ["reading", "hiking"],
        "location": "capetown"
    },
    {
        "name": "Leonie Köster",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/85w5NoHwpTaNapP/download",
        "score": 4.7,
        "birth_date": "1997-01-01",
        "bio": """
            Hey, ich bin Leonie und ich bin vor 17 Jahren mit meiner Familie aus Deutschland nach Kapstadt gezogen. Ich bin 27 Jahre alt und ich liebe es, dir Kapstadt aus meiner Sicht zu präsentieren.

            Obwohl ich in Deutschland geboren wurde, fühle ich mich Kapstadt tief verbunden und betrachte es als meine zweite Heimat. Ich liebe es, dich auf eine Reise durch die Stadt mitzunehmen und dir die verschiedensten Facetten von Kapstadt zu erklären – von den historischen Straßen von Bo-Kaap bis zu den atemberaubenden Stränden von Clifton.

            Ich bin eine offene und freundliche Person und ich freue mich darauf, dich kennenzulernen. Ich bin stolz darauf, Kapstadt zu meiner Heimat gemacht zu haben und ich möchte, dass du die Stadt so erlebst, wie ich sie erlebe – als eine Stadt voller Kontraste und atemberaubender Schönheit.

            In meiner Freizeit gehe ich gerne wandern oder verbringe Zeit mit meiner Familie und Freunden. Ich liebe es, neue Restaurants und Cafés zu entdecken und mich von der kulinarischen Vielfalt der Stadt inspirieren zu lassen.

            Ich bin sicher, dass ich dir Kapstadt auf eine einzigartige Weise näherbringen kann und ich freue mich darauf, dich bald willkommen zu heißen
        """,
        "languages": ["german", "english"],
        "hobbies": ["reading", "hiking", "gaming"],
        "location": "capetown"
    },
    {
        "name": "Til Stratmann",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/G9rBSYn8YcasNm5/download",
        "score": 4.0,
        "birth_date": "2000-04-01",
        "bio": """
            Hey, ich bin Til und ich wurde in Greytown, in der Nähe von Durban, geboren. Meine Eltern sind Deutsche und ich bin zweisprachig aufgewachsen. Vor sieben Jahren bin ich für mein Studium nach Johannesburg gezogen und seitdem lebe ich hier.

            Johannesburg ist eine Stadt, die mich von Anfang an fasziniert hat. Ich liebe die lebendige Kulturszene und die vielfältigen Möglichkeiten, die die Stadt bietet. Als Local Mentor erkläre ich dir gerne, wo die versteckten Schätze der Stadt liegen – von den Kunstgalerien im hippen Stadtteil Maboneng bis hin zu den historischen Gebäuden in der Innenstadt.

            Ich bin ein weltoffener Mensch und liebe es, neue Leute kennenzulernen. Als Sohn von deutschen Eltern fühle ich mich in beiden Kulturen zu Hause und genieße es, diese unterschiedlichen Einflüsse in meinem Leben zu kombinieren. Wenn ich nicht gerade als Local Mentor unterwegs bin, verbringe ich gerne Zeit mit Freunden und Familie oder gehe laufen.

            Ich bin sicher, dass ich dir Johannesburg auf eine einzigartige Weise näherbringen kann und ich freue mich darauf, dich bald kennenzulernen!
        """,
        "languages": ["english", "german", "zulu"],
        "hobbies": ["reading", "drawing"],
        "location": "johannesburg"
    },
    {
        "name": "Elsabe Viljoen",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/pYoq3G8CGJSbb87/download",
        "score": 4.9,
        "birth_date": "1992-02-20",
        "bio": """
            Hi zusammen, ich bin Elsabe und ich bin in Johannesburg geboren und aufgewachsen. Ich bin 31 Jahre alt und ich liebe es, Menschen von Südafrika zu begeistern!

            Johannesburg ist eine Stadt voller Kontraste und ich finde es faszinierend, wie sich die Stadt ständig weiterentwickelt. Als Local Mentor zeige ich dir gerne bei unserem Treffen die verschiedenen Seiten der Stadt – von den glitzernden Wolkenkratzern im Finanzviertel bis hin zu den lebendigen Stadtteilen, in denen man traditionelle Gerichte probieren kann.

            Ich bin eine neugierige und aufgeschlossene Person und ich liebe es, neue Leute kennenzulernen. Wenn ich nicht gerade als Local Mentor unterwegs bin, verbringe ich gerne Zeit in Cafés und Buchläden oder gehe in einem der vielen Parks der Stadt spazieren.

            Ich bin stolz darauf, in Johannesburg zu leben und ich bin sicher, dass ich dir die Stadt auf eine einzigartige Weise näherbringen kann. Egal ob du zum ersten Mal hier bist oder die Stadt schon kennst – ich freue mich darauf, dich in Johannesburg zu treffen und mit dir meine persönlichen Geheimtipps zu teilen!
        """,
        "languages": ["afrikaans", "english", "german"],
        "hobbies": ["photography", "hiking"],
        "location": "johannesburg"
    },
    {
        "name": "Zinhle Ngcobo",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/pYoq3G8CGJSbb87/download",
        "score": 4.9,
        "birth_date": "1992-02-20",
        "bio": """
            Hey du, ich bin Zinhle und ich komme aus Johannesburg – oder wie ich gerne sage: Joburg, Baby! Ich liebe meine Stadt und ich kann es kaum erwarten, dass du sie auch erleben wirst.

            Als Local Mentor bin ich immer für einen Witz oder eine lustige Geschichte zu haben. Ich zeige dir nicht nur, wo die bekannten Sehenswürdigkeiten zu finden sind, sondern auch die geheimen Ecken, die du in keinem Reiseführer findest.

            Ich bin eine echte Joburgerin und ich kenne alle coolen Bars, Restaurants und Clubs der Stadt. Ich gebe zu, ich bin ein bisschen verwöhnt, was das angeht, aber ich bin sicher, dass ich auch für dich etwas Passendes finden werde. Wenn du dich für Kultur und Geschichte interessierst, dann habe ich auch ein paar Tricks auf Lager, um dich zu beeindrucken.

            Also, worauf wartest du noch? Lass uns in Joburg am Flughafen treffen und eine tolle Zeit zusammen haben!
        """,
        "languages": ["afrikaans", "english", "german"],
        "hobbies": ["photography", "hiking"],
        "location": "johannesburg"
    },
    {
        "name": "Muster Ngcobo",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/pYoq3G8CGJSbb87/download",
        "score": 4.9,
        "birth_date": "1992-02-20",
        "bio": """
            Hey du, ich bin Zinhle und ich komme aus Johannesburg – oder wie ich gerne sage: Joburg, Baby! Ich liebe meine Stadt und ich kann es kaum erwarten, dass du sie auch erleben wirst.

            Als Local Mentor bin ich immer für einen Witz oder eine lustige Geschichte zu haben. Ich zeige dir nicht nur, wo die bekannten Sehenswürdigkeiten zu finden sind, sondern auch die geheimen Ecken, die du in keinem Reiseführer findest.

            Ich bin eine echte Joburgerin und ich kenne alle coolen Bars, Restaurants und Clubs der Stadt. Ich gebe zu, ich bin ein bisschen verwöhnt, was das angeht, aber ich bin sicher, dass ich auch für dich etwas Passendes finden werde. Wenn du dich für Kultur und Geschichte interessierst, dann habe ich auch ein paar Tricks auf Lager, um dich zu beeindrucken.

            Also, worauf wartest du noch? Lass uns in Joburg am Flughafen treffen und eine tolle Zeit zusammen haben!
        """,
        "languages": ["afrikaans", "english", "german"],
        "hobbies": ["photography", "hiking"],
        "location": "johannesburg"
    },
    {
        "name": "Sample Ngcobo",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/pYoq3G8CGJSbb87/download",
        "score": 4.9,
        "birth_date": "1992-02-20",
        "bio": """
            Hey du, ich bin Zinhle und ich komme aus Johannesburg – oder wie ich gerne sage: Joburg, Baby! Ich liebe meine Stadt und ich kann es kaum erwarten, dass du sie auch erleben wirst.

            Als Local Mentor bin ich immer für einen Witz oder eine lustige Geschichte zu haben. Ich zeige dir nicht nur, wo die bekannten Sehenswürdigkeiten zu finden sind, sondern auch die geheimen Ecken, die du in keinem Reiseführer findest.

            Ich bin eine echte Joburgerin und ich kenne alle coolen Bars, Restaurants und Clubs der Stadt. Ich gebe zu, ich bin ein bisschen verwöhnt, was das angeht, aber ich bin sicher, dass ich auch für dich etwas Passendes finden werde. Wenn du dich für Kultur und Geschichte interessierst, dann habe ich auch ein paar Tricks auf Lager, um dich zu beeindrucken.

            Also, worauf wartest du noch? Lass uns in Joburg am Flughafen treffen und eine tolle Zeit zusammen haben!
        """,
        "languages": ["afrikaans", "english", "german"],
        "hobbies": ["photography", "hiking"],
        "location": "johannesburg"
    },
    {
        "name": "Test Ngcobo",
        "profile_image": "https://hochschule-rhein-waal.sciebo.de/s/pYoq3G8CGJSbb87/download",
        "score": 4.9,
        "birth_date": "1992-02-20",
        "bio": """
            Hey du, ich bin Zinhle und ich komme aus Johannesburg – oder wie ich gerne sage: Joburg, Baby! Ich liebe meine Stadt und ich kann es kaum erwarten, dass du sie auch erleben wirst.

            Als Local Mentor bin ich immer für einen Witz oder eine lustige Geschichte zu haben. Ich zeige dir nicht nur, wo die bekannten Sehenswürdigkeiten zu finden sind, sondern auch die geheimen Ecken, die du in keinem Reiseführer findest.

            Ich bin eine echte Joburgerin und ich kenne alle coolen Bars, Restaurants und Clubs der Stadt. Ich gebe zu, ich bin ein bisschen verwöhnt, was das angeht, aber ich bin sicher, dass ich auch für dich etwas Passendes finden werde. Wenn du dich für Kultur und Geschichte interessierst, dann habe ich auch ein paar Tricks auf Lager, um dich zu beeindrucken.

            Also, worauf wartest du noch? Lass uns in Joburg am Flughafen treffen und eine tolle Zeit zusammen haben!
        """,
        "languages": ["afrikaans", "english", "german"],
        "hobbies": ["photography", "hiking"],
        "location": "johannesburg"
    }
]

# Step 1: Create 10 users
created_users = []

print("📦 Creating 10 users...")

for i, mentor in enumerate(mentors):
    role = "mentor" if i % 2 == 0 else "user"  # Make every other user a mentor
    name = mentor["name"].lower().replace(" ", "_")
    email = f"{name}@example.com"
    payload = {
        "name": f"user{i}" if role == "user" else mentor["name"],
        "email": f"user{i}@example.com" if role == "user" else email,
        "password": "secret123",
        "role": role,
        "birth_date": "2000-01-01T00:00:00Z",  # Example date
    }

    res = requests.post(f"{BASE_URL}/users/register", json=payload)
    if res.status_code in [200, 201]:
        user = res.json()
        print(f"✅ Created user{i} with role: {role}")
        created_users.append(user)
    else:
        print(f"❌ Failed to create user{i}: {res.text}")


time.sleep(1)

# Step 2: For users with role 'mentor', create a mentor record
print("\n🎓 Creating mentors for users with role 'mentor'...")

for i, user in enumerate(created_users):
    user_id = user.get("id")
    if not user_id:
        continue

    # Fetch user to confirm role
    res = requests.get(f"{BASE_URL}/users/{user_id}")
    if res.status_code != 200:
        print(f"⚠️ Could not fetch user {user_id}")
        continue

    role = res.json().get("role")
    if role != "mentor":
        print(f"⏭ Skipping user {user_id}, role is '{role}'")
        continue

    mentor_payload = {
        "userID": user_id,
        "location": mentors[i]["location"],
        "bio": mentors[i]["bio"],
        "profile_image": mentors[i]["profile_image"],
        "score": mentors[i]["score"],
        "languages": mentors[i]["languages"],
        "hobbies": mentors[i]["hobbies"],
    }

    res = requests.post(f"{BASE_URL}/mentors", json=mentor_payload)
    if res.status_code in [200, 201]:
        print(f"✅ Created mentor for user {user_id}")
    else:
        print(f"❌ Failed to create mentor for user {user_id}: {res.text}")
