from fastmcp import FastMCP

mcp = FastMCP("Expense Tracker MCP")

@mcp.tool()
def add_expense(amount: float, date:str, category:str, notes:str) -> str:
    """Adding An Expense"""
    
    row = {"amount":amount, "date": date, "category": category, "notes":notes}
    
    return f"Added expense sucessfully {row}"

@mcp.tool(annotations={"readOnlyHint": True})
def get_expense(from_date: str, to_date: str) -> list:
    """Getting Expense based on the User defined Timestamps"""
    
    return [{"expnse1":123},{"expnse2":345}]

@mcp.tool()
def update_expense(id : int, amount: int = 0 , category: str = "", notes: str="") -> str:
    """Updating an expness"""
    
    rows = {}
    
    if id is None or id <= 0:
        return f"id is wrong please check"
    
    if amount > 0:
        rows["amount"] = amount
            
    if len(category) > 0  :
        rows["category"] = category
        
    if len(notes) > 0:
        rows["notes"] = notes
        
    return f"updated the row sucessfully {rows}"

@mcp.tool(annotations={"destructiveHint":True})
def delete_expense(id:int, date:str) -> str:
    """Delete an expense or based on the date"""
    
    if id is not None:
        return f"Deleted {id} sucessfully"
    
    if date is not None:
        return f"Deleted expense on date {date}"
    

if __name__ == "__main__":
    # mcp.run()
    mcp.run(transport="http",host="127.0.0.1",port=800)
    
