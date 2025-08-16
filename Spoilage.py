import random

def simulate_spoilage(days=30, mean_daily_spoil=0.0055, variation=0.002, trials=1000):
    results = []
    for _ in range(trials):
        fresh = 1.0
        for _ in range(days):
            # Random daily spoil rate around mean (± variation)
            daily_spoil = random.uniform(mean_daily_spoil - variation, mean_daily_spoil + variation)
            # Ensure spoil rate is not negative
            daily_spoil = max(daily_spoil, 0)
            
            spoiled_today = fresh * daily_spoil
            fresh -= spoiled_today
        
        total_spoiled = 1.0 - fresh
        results.append(total_spoiled)
    
    avg_spoilage = sum(results) / len(results)
    print(f"Average total spoilage over {days} days (mean daily spoil {mean_daily_spoil*100:.2f}% ± {variation*100:.2f}%): {avg_spoilage*100:.2f}%")
    print(f"Min spoilage: {min(results)*100:.2f}%, Max spoilage: {max(results)*100:.2f}%")

    return results

# Run the simulation
simulate_spoilage()
