
from context.context_manager import MCPContextManager
from scripts.break_recommender import recommend
import time
if __name__=='__main__':
    mcp=MCPContextManager()
    for i in range(4):
        mcp.update(posture_label='Slouched' if i%2==0 else 'Good', fatigue_score=0.5+i*0.1, blink_rate=12-i)
        print(mcp.to_json()); print('Recommendation:', recommend(mcp.snapshot())); time.sleep(0.5)
