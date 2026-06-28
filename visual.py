import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns 
from collections import Counter
df = pd.read_csv('cleaned_data.csv')
#dta prepare
all_text = "".join(df['Headline'].astype(str).str.lower())
words = [w for w in all_text.split() if len(w) > 4]
common_words = pd.DataFrame(Counter(words).most_common(10), columns=['Word','Frequency'])
#graph
plt.figure(figsize=(12,6))
sns.set_style("darkgrid")
plot = sns.barplot(x='Frequency', y='Word', data=common_words,palette='viridis')
plt.title("Top 10 most frequent topics in news headlines", fontsize=16, fontweight='bold')
plt.xlabel('Frequency Count', fontsize=12)
plt.ylabel('Keywords', fontsize=12)

# Show
plt.tight_layout()
plt.savefig('news_trends_chart.png')
print("Professional visualization saved as 'news_trends_chart.png'")
plt.show()
