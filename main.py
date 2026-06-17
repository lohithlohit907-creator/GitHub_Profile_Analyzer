import requests
from datetime import datetime

class GithubAnalyzer:

    def __init__(self):
        self.username=""
        self.profile_data={}
        self.repositories=[]
# ============Get profile===================
    def get_profile(self):
        
        url=f"https://api.github.com/users/{self.username}"
        response=requests.get(
              url,
              timeout=5
          )
          
        if response.status_code==200:
              self.profile_data=response.json()

              return True
          
        elif response.status_code==404:
            print("Github user not found.")          

            return False
        
        else :
            print(f"Error:{response.status_code}")

            return False

    
# =================Get repositories========================
    def get_repositories(self):
        
        url=f"https://api.github.com/users/{self.username}/repos"

        response=requests.get(
            url,
            timeout=5
        )
        if response.status_code==200:
            self.repositories=response.json()
            return True
        
        return False
    
# =================Calculate age=================
    def calculate_account_age(self):
        created_at=self.profile_data["created_at"]

        created_date=datetime.strptime(
            created_at,
            "%Y-%m-%dT%H:%M:%SZ"
        )
        today=datetime.now()
        age=today.year - created_date.year
        return age
# =======================display profile====================
    def display_profile(self):

        data = self.profile_data

        print("\n===== GITHUB PROFILE ANALYZER =====\n")

        print("Username:", data["login"])
        print("Name:", data.get("name") or "Not Mentioned")
        print("Bio:", data.get("bio") or "Not Mentioned")
        print("Location:", data.get("location") or "Not Mentioned")
        print("Company:", data.get("company") or "Not Mentioned")

        print("\n--- Statistics ---")

        print("Followers:", data["followers"])
        print("Following:", data["following"])
        print("Public Repositories:", data["public_repos"])

        print("\n--- Account Information ---")

        print("Profile URL:", data["html_url"])
        print("Account Created:", data["created_at"])
        print("Account Age:", self.calculate_account_age(), "years")
        
# =======================display repositories===================
    def display_repositories(self):

        print("\n===== TOP 5 REPOSITORIES =====\n")

        sorted_repos = sorted(
        self.repositories,
        key=lambda repo: repo["stargazers_count"],
        reverse=True
            )

        for index, repo in enumerate(
        sorted_repos[:5],
        start=1 
            ):

            print(
                f"{index}. "
                f"{repo['name']} | "
                f"⭐ {repo['stargazers_count']} | "
                f"Language: {repo.get('language') or 'Unknown'}"
            )
        
# =======================save report===============================
    def save_report(self):

        data = self.profile_data

        with open("report.txt", "w") as file:

            file.write("===== GITHUB PROFILE REPORT =====\n\n")

            file.write(f"Username: {data['login']}\n")
            file.write(f"Name: {data.get('name') or 'Not Mentioned'}\n")
            file.write(f"Bio: {data.get('bio') or 'Not Mentioned'}\n")
            file.write(f"Location: {data.get('location') or 'Not Mentioned'}\n")
            file.write(f"Company: {data.get('company') or 'Not Mentioned'}\n")

            file.write("\n--- Statistics ---\n")

            file.write(f"Followers: {data['followers']}\n")
            file.write(f"Following: {data['following']}\n")
            file.write(f"Public Repositories: {data['public_repos']}\n")

            file.write("\n--- Account Information ---\n")

            file.write(f"Profile URL: {data['html_url']}\n")
            file.write(f"Account Created: {data['created_at']}\n")
            file.write(
                f"Account Age: {self.calculate_account_age()} years\n"
            )
# ========================run======================
    def run(self):
        self.username=input("Enter Github username:")

        try:
            if self.get_profile():
                self.get_repositories()
                self.display_profile()
                self.display_repositories()
                self.save_report()
                print("Report saved successfully")

        except requests.exceptions.Timeout:
            print("Request timed out")        

        except requests.exceptions.ConnectionError:
            print("Internet connection problem")    

        except Exception as e:
            print("Error:",e)    


analyzer=GithubAnalyzer()
analyzer.run()









