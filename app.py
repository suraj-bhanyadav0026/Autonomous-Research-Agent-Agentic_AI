#!/usr/bin/env python3
"""
Autonomous Research Agent - LangChain ReAct Agent
Generates structured reports via web search + Wikipedia + LLM analysis.
"""

from agent import run_research
import time

def main():
    print("🚀 Starting Autonomous Research Agent...\n")
    
    topics = [
        "Impact of AI in Healthcare",
        "Blockchain in Supply Chain"
    ]
    
    for i, topic in enumerate(topics, 1):
        print(f"🔍 Researching [{i}/2]: {topic}")
        print("=" * 60)
        
        try:
            # Agent researches autonomously (tools + ReAct reasoning)
            report = run_research(topic)
            
            print(f"\n📄 REPORT {i}: {topic}\n")
            print(report)
            print("\n" + "="*60)
            
            # Save structured output
            with open(f"output{i}.txt", "w", encoding="utf-8") as f:
                f.write(report)
            print(f"💾 Saved: output{i}.txt")
            
        except Exception as e:
            print(f"❌ Error on topic {topic}: {e}")
        
        time.sleep(1)  # Brief pause between runs
    
    print("\n✅ Research complete! Check output1.txt & output2.txt")
    print("Demo: Edit topics list or run python app.py")

if __name__ == "__main__":
    main()

