from src.graph.workflow import build_graph
import sys

def visualize():
    """Generate and display graph visualization"""
    try:
        print("Building graph...")
        graph = build_graph()
        
        print("\n" + "="*50)
        print("LANGGRAPH WORKFLOW VISUALIZATION")
        print("="*50 + "\n")
        
        # Generate Mermaid diagram
        mermaid_code = graph.get_graph().draw_mermaid()
        print("Mermaid Diagram Code:")
        print("-" * 50)
        print(mermaid_code)
        print("-" * 50)
        
        # Print graph structure
        print("\nGraph Structure:")
        print("-" * 50)
        print(f"Nodes: {list(graph.get_graph().nodes.keys())}")
        print(f"Edges: {[(e[0], e[1]) for e in graph.get_graph().edges]}")
        
        print("\n✅ Visualization complete!")
        print("\nCopy the Mermaid code above to: https://mermaid.live/")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    visualize()
