# Gyan Builds AI · Lesson 00 · Course introduction
# 00_agent_idea.py: the agent loop in plain Python
# No AI yet: a tiny smart-home "agent"

readings = [31, 24, 35]     # room temperatures (fake)

for temp in readings:       # one round per reading
    print("Sensor:", temp)  # 1. Perception: read
    if temp > 30:           # 2. Reasoning: decide
        action = "AC on"    #    too hot
    else:
        action = "AC off"   #    comfortable
    print("  Action:", action)   # 3. Action: do it

hot = 0                     # 4. Learning: memory
for temp in readings:       # look back at every round
    if temp > 30:
        hot = hot + 1       # count the hot ones
print("Hot rounds:", hot, "of", len(readings))
if hot > len(readings) / 2:      # mostly hot?
    print("Learned: start the AC earlier")
