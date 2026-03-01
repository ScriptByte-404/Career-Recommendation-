def get_recommendation(stream, interests, skills):
    recommendations = {
        "Science": [
            {"title": "Engineer", "description": "Design and build solutions using science and technology.", "salary": "$60,000 - $120,000", "future_study": "Engineering degree"},
            {"title": "Doctor", "description": "Help people by diagnosing and treating illnesses.", "salary": "$100,000 - $200,000", "future_study": "Medical school"},
            {"title": "Scientist", "description": "Research and discover new knowledge in various fields.", "salary": "$70,000 - $130,000", "future_study": "PhD in Science"},
            {"title": "Pharmacist", "description": "Prepare and dispense medications.", "salary": "$80,000 - $150,000", "future_study": "Pharmacy school"},
            {"title": "Biotechnologist", "description": "Apply technology to biological systems.", "salary": "$65,000 - $110,000", "future_study": "Biotechnology degree"}
        ],
        "Management": [
            {"title": "Business Manager", "description": "Oversee business operations and strategies.", "salary": "$50,000 - $100,000", "future_study": "MBA"},
            {"title": "Entrepreneur", "description": "Start and run your own business.", "salary": "$40,000 - $150,000+", "future_study": "Business courses"},
            {"title": "Financial Analyst", "description": "Analyze financial data for investment decisions.", "salary": "$55,000 - $95,000", "future_study": "Finance degree"},
            {"title": "Marketing Manager", "description": "Develop strategies to promote products.", "salary": "$50,000 - $90,000", "future_study": "Marketing degree"},
            {"title": "HR Manager", "description": "Manage human resources in organizations.", "salary": "$55,000 - $100,000", "future_study": "HR Management"}
        ],
        "Humanities": [
            {"title": "Journalist", "description": "Research and report news stories.", "salary": "$40,000 - $80,000", "future_study": "Journalism degree"},
            {"title": "Teacher", "description": "Educate and inspire students.", "salary": "$40,000 - $70,000", "future_study": "Education degree"},
            {"title": "Social Worker", "description": "Help people overcome challenges.", "salary": "$40,000 - $65,000", "future_study": "Social Work degree"},
            {"title": "Lawyer", "description": "Advocate for justice and legal rights.", "salary": "$60,000 - $150,000", "future_study": "Law school"},
            {"title": "Historian", "description": "Study and interpret historical events.", "salary": "$45,000 - $75,000", "future_study": "History degree"}
        ],
        "Arts": [
            {"title": "Artist", "description": "Create visual art and express creativity.", "salary": "$30,000 - $100,000", "future_study": "Fine Arts degree"},
            {"title": "Designer", "description": "Design products, graphics, or spaces.", "salary": "$45,000 - $90,000", "future_study": "Design degree"},
            {"title": "Musician", "description": "Perform or compose music.", "salary": "$35,000 - $120,000", "future_study": "Music degree"},
            {"title": "Writer", "description": "Create written content for books or media.", "salary": "$40,000 - $80,000", "future_study": "Creative Writing"},
            {"title": "Photographer", "description": "Capture and edit visual images.", "salary": "$35,000 - $70,000", "future_study": "Photography courses"}
        ]
    }

    if stream in recommendations:
        recs = recommendations[stream]
        # Simple selection based on interests/skills
        if "Science" in interests or "Technical" in skills:
            return recs[0]  # Engineer
        elif "Business" in interests or "Leadership" in skills:
            return recs[1]  # Manager/Entrepreneur
        elif "Communication" in skills or "Literature" in interests:
            return recs[2] if len(recs) > 2 else recs[0]  # Scientist/Writer
        else:
            return recs[0]  # Default first
    else:
        return {
            "title": "General Professional",
            "description": "Based on your inputs, a general professional career.",
            "salary": "$40,000 - $80,000",
            "future_study": "Further education in your interest area."
        }