class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        email_graph = defaultdict(list)
        email_to_name = {}

        for account in accounts:
            name = account[0]
            first_email = account[1]

            for email in account[1:]:
                email_graph[first_email].append(email)
                email_graph[email].append(first_email)
                email_to_name[email] = name

        def dfs(email: str, associated_emails: list, visited: set):
            neighbors = email_graph[email]
            visited.add(email)
            associated_emails.append(email)

            for neighbor in neighbors:
                if neighbor not in visited:
                    dfs(neighbor, associated_emails, visited)


        visited = set()
        result = []
        email_list = [account[1:] for account in accounts]

        for emails in email_list:
            for email in emails:
                if email not in visited:    
                    associated_emails = []
                    dfs(email, associated_emails, visited)
                    name = email_to_name[email]
                    result.append([name] + sorted(associated_emails))
        
        return result















        