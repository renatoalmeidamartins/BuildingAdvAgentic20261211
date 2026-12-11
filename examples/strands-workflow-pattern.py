from strands import Agent


def process_workflow(notes: str) -> str:
    model="us.amazon.nova-pro-v1:0"
    researcher = Agent(
        system_prompt="Extract the facts in the supplied incident notes.",
        callback_handler=None,
        model=model
    )
    analyst = Agent(
        system_prompt="Analyze the supplied facts. Distinguish causes from guesses.",
        callback_handler=None,
        model=model
    )
    writer = Agent(
        system_prompt="Write a concise incident report from the supplied analysis.",
        callback_handler=None,
        model=model
    )

    facts = researcher(f"Extract facts from these notes:\n{notes}")
    analysis = analyst(f"Analyze these incident facts:\n{facts}")
    print ("-----------------\n\n")
    print (facts)
    print ("-----------------\n\n")

    print (analysis)
    print ("-----------------\n\n")

    report = writer(f"Write a report from this analysis:\n{analysis}")
    return str(report)


# Fictional notes keep the example independent of external data sources.
notes = (
    "09:00: deployed version 2.3. 09:05: checkout errors increased. "
    "09:12: rolled back to version 2.2. 09:15: error rate returned to normal. "
    "Root cause has not been confirmed."
)
print(process_workflow(notes))