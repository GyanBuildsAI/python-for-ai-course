# Gyan Builds AI · Lesson 00 · Practice
# my_agent.py: an email-sorting "agent" (fake emails)

emails = ["Invoice for March", "Team lunch on Friday",
          "Your invoice is ready", "Meeting moved to 3pm"]
finance = 0                       # memory: count invoices

for subject in emails:            # one round per email
    print("Email:", subject)      # 1. Perception: read
    if "invoice" in subject.lower():  # 2. Reasoning
        folder = "Finance"
        finance = finance + 1     # 4. Learning: remember
    else:
        folder = "Inbox"
    print("  Move to:", folder)   # 3. Action: do it

print("Invoices today:", finance)
