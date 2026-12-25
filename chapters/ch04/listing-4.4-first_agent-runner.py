# Listing 4.4 — first_agent.py runner
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 4, Section 4.7 Assemble the First Custom Agent

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", required=True)
    parser.add_argument("--endpoint", required=True)
    parser.add_argument("--experiment", required=True)
    parser.add_argument("--question", required=True)
    args = parser.parse_args()

    workspace = WorkspaceClient(profile=args.profile)
    mlflow.set_tracking_uri(f"databricks://{args.profile}")
    mlflow.set_experiment(args.experiment)
    mlflow.langchain.autolog()

    model = ChatDatabricks(
        endpoint=args.endpoint,
        workspace_client=workspace,
        max_tokens=800,
        timeout=30.0,
        max_retries=1,
    )
    graph = build_agent(model)
    result = graph.invoke(
        {"messages": [
            {"role": "user", "content": args.question}
        ]},
        config={"recursion_limit": 8},
    )
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
