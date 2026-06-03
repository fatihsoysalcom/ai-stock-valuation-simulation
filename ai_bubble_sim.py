import random

def simulate_ai_market(num_days=100, initial_price=100, growth_factor=1.05, bubble_burst_chance=0.02, volatility=0.03):
    """Simulates a simplified AI market, showing potential for a bubble.

    Args:
        num_days (int): Number of simulation days.
        initial_price (float): Starting price of AI stocks.
        growth_factor (float): Base daily growth factor.
        bubble_burst_chance (float): Probability of a market crash.
        volatility (float): Random fluctuation factor.

    Returns:
        list: A list of daily prices.
    """
    prices = [initial_price]
    for day in range(1, num_days):
        current_price = prices[-1]
        
        # Simulate speculative growth (potential bubble)
        speculative_growth = random.uniform(0.95, growth_factor * 1.2) # Higher potential growth
        
        # Simulate random market noise/volatility
        noise = random.uniform(1 - volatility, 1 + volatility)
        
        new_price = current_price * speculative_growth * noise
        
        # Simulate bubble burst event
        if random.random() < bubble_burst_chance:
            print(f"\n--- Market Crash on Day {day}! ---")
            new_price *= random.uniform(0.3, 0.7) # Significant price drop
            bubble_burst_chance = 0.005 # Lower chance after a burst
        
        # Ensure price doesn't go below a reasonable floor
        new_price = max(new_price, initial_price * 0.1)
        
        prices.append(new_price)
        
        # Print status for key moments
        if day % 20 == 0 or new_price > initial_price * 3 or new_price < initial_price * 0.5:
            print(f"Day {day}: Price = {new_price:.2f}")
            
    return prices

if __name__ == "__main__":
    print("--- AI Market Bubble Simulation ---")
    # This simulation models how AI stock prices might inflate rapidly due to hype
    # and then potentially crash if fundamentals don't support the valuation.
    # The 'speculative_growth' factor can represent irrational exuberance.
    simulated_prices = simulate_ai_market(num_days=150, initial_price=50, growth_factor=1.08, bubble_burst_chance=0.03, volatility=0.04)
    
    print("\nSimulation finished.")
    print(f"Final price: {simulated_prices[-1]:.2f}")
    
    # Basic check for potential bubble characteristics
    peak_price = max(simulated_prices)
    final_price = simulated_prices[-1]
    
    if peak_price > initial_price * 5 and final_price < peak_price * 0.6:
        print("\nAnalysis: The simulation shows characteristics of a bubble: rapid rise followed by a significant drop.")
    elif peak_price > initial_price * 3:
        print("\nAnalysis: The simulation shows strong growth, potentially indicating high investor enthusiasm.")
    else:
        print("\nAnalysis: The simulation shows moderate growth without extreme inflation.")
