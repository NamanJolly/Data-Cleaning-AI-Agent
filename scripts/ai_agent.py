import openai
import pandas as pd
from dotenv import load_dotenv
import os
from langchain_openai import OpenAI
from langgraph.graph import StateGraph, END
from pydantic import BaseModel, Field

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

if not openai_api_key:
    raise ValueError("OpenAI API Key not found in environment variables.")

llm = OpenAI(openai_api_key=openai_api_key, temperature=0)

class CleaningState(BaseModel):
    """State schema defining input and output for the LangGraph Agent"""
    input_text: str = Field(..., description="The input text to be processed")
    structured_response: str = Field("", description="The processed output text")
    
class AIAgent:
    def __init__(self):
        self.graph=self.create_graph()
    
    def create_graph(self):
        """Creates and returns a  LangGraph agent graph with state management."""
        
        graph=StateGraph(CleaningState)
        
        def agent_logic(state: CleaningState) -> CleaningState:
            """Processes input and returns s structured response"""
            response = llm.invoke(state.input_text)
            
            return {"input_text": state.input_text, "structured_response": response}
        
        graph.add_node("cleaning_agent", agent_logic)
        graph.add_edge("cleaning_agent", END)
        graph.set_entry_point("cleaning_agent")
        return graph.compile()
    
    def process_data(self, df, batch_size=20):
        """Processes data in batches to avoid OpenAI's token limit"""
        cleaned_responses = []
        
        for i in range(0, len(df), batch_size):
            df_batch = df.iloc[i:i+batch_size]
            
            prompt = f"""
            You are an AI Date Cleaning Agent. Analyze the dataset:
            
            {df_batch.to_string()}
            
            Identify missing values, choose the best imputation strategy (mean, median, mode),
            remove duplicates, and format text correctly.
            
            Return the cleaned data as structured text.
            """
            
            state = CleaningState(input_text=prompt, structured_response="")
            response=self.graph.invoke(state)
            
            if isinstance(response, dict):
                response = CleaningState(**response)
            
            cleaned_responses.append(response.structured_response)
            
        return "\n".join(cleaned_responses)
        
    


