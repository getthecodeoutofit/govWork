def generate_answer(intent_data, df):
    if df.empty:
        return "Sorry, I couldn’t interpret that question or there is insufficient data."

    response = "Here’s the comparison:\n"

    # use 'main_state' instead of 'state'
    for s in df['main_state'].unique():
        avg = df.loc[df['main_state'] == s, 'avg_rainfall'].mean()
        response += f"• {s}: {avg:.2f} mm average annual rainfall\n"

    # Optionally, compare them
    if len(df['main_state'].unique()) == 2:
        s1, s2 = df['main_state'].unique()
        avg1 = df.loc[df['main_state'] == s1, 'avg_rainfall'].mean()
        avg2 = df.loc[df['main_state'] == s2, 'avg_rainfall'].mean()
        diff = avg2 - avg1
        higher = s2 if diff > 0 else s1
        response += f"\nOverall, {higher} received {abs(diff):.1f} mm more rainfall on average."

    return response
