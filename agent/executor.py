from agent_tools.eligibility_tool import check_eligibility

def execute(action, memory):
    if action == "CHECK_ELIGIBILITY":
        return check_eligibility(
            memory.get("age"),
            memory.get("income")
        )
