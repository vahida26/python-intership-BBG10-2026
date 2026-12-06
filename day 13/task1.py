from bs4 import BeautifulSoup

html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

soup = BeautifulSoup(html_content, "html.parser")

# 1. Name by ID
name_tag = soup.find(id="name")
print("Name:", name_tag.text)

# 2. Role by Class Name
role_tag = soup.find(class_="role")
print("Role:", role_tag.text)
