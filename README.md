# 🛒 E-Commerce Product Recommendation Engine

## 📖 Project Overview
This project is an end-to-end e-commerce product recommendation engine built using core Data Structures and Algorithms (DSA) in Python[cite: 1]. It simulates an industry-standard recommender system that ingests user interaction logs, generates product candidates, and ranks them to serve personalized real-time recommendations[cite: 1]. 

## ⚠️ Problem Statement
In online shopping, relying on manual search leads to user drop-off. Relevant product discovery—such as personalized home feeds, "similar items," and cart cross-sells—is a core revenue lever[cite: 1]. This engine solves the problem of information overload by automatically calculating relevance scores and suggesting the most suitable items based on user history, effectively increasing conversion metrics[cite: 1].

## ⚙️ Features
* **Personalized Recommendations:** Suggests products based on a user's search history, cart items, and global product ratings[cite: 1].
* **Smart Filtering:** Automatically excludes products the user has already purchased from the recommendation pool[cite: 1].
* **Modular Architecture:** Clean separation of data models and recommendation logic[cite: 1].
* **Real-time Processing:** Uses highly optimized data structures to ensure low-latency performance[cite: 1].

## 🧠 DSA Concepts & Algorithm Explanation
This project heavily relies on efficient data structures to simulate high-performance backend logic[cite: 1]:
* **HashMaps (Dictionaries):** Used for $O(1)$ time complexity lookups of product details, user profiles, and category groupings[cite: 1].
* **Priority Queues (Min-Heaps):** Instead of sorting the entire product catalog, a heap of size $N$ is maintained to efficiently extract the top $N$ recommended products in $O(M \log N)$ time[cite: 1].
* **Sorting:** Used for the final arrangement of the extracted top candidates in descending order of their relevance score[cite: 1].
* **Arrays/Sets:** Used to store distinct user interactions like purchase history and cart items to prevent duplicate recommendations[cite: 1].

**Algorithm Flow:**
1. Ingest user context (search history, cart items, purchases)[cite: 1].
2. Iterate through the product catalog[cite: 1].
3. Filter out items already present in the user's purchase history[cite: 1].
4. Calculate a dynamic similarity score based on category matches and base ratings[cite: 1].
5. Push scores into a Min-Heap[cite: 1].
6. Retrieve and sort the top $N$ items for the final output[cite: 1].

## 📂 Folder Structure
\`\`\`text
E-Commerce-Product-Recommendation-Engine/
│
├── src/                # Core logic
│   ├── __init__.py     # Package initialization
│   ├── models.py       # Data models (Product, User classes)
│   └── engine.py       # Recommendation algorithms and HashMaps
│
├── images/             # Screenshots for documentation
│   └── terminal_output.png
│
├── main.py             # Entry point and virtual simulation
└── README.md           # Project documentation
\`\`\`
*(Folder structure based on project requirements[cite: 1])*

## 🚀 How to Run
1. Clone this repository to your local machine:
   \`\`\`bash
   git clone https://github.com/YOUR_USERNAME/E-Commerce-Recommendation-Engine-DSA.git
   \`\`\`
2. Navigate into the project directory:
   \`\`\`bash
   cd E-Commerce-Recommendation-Engine-DSA
   \`\`\`
3. Execute the simulation script:
   \`\`\`bash
   python main.py
   \`\`\`

## 📊 Sample Output
When you run the simulation, the engine evaluates a sample user's behavior and outputs ranked suggestions[cite: 1]:

\`\`\`text
[Target User]: U1
[Search History]: ['Electronics']
[Items in Cart]: {'P6'}
[Purchase History]: {'P1'}

Calculating Similarity Scores and Ranking candidates...

--- TOP RECOMMENDED PRODUCTS ---
1. Mechanical Keyboard
    Category: Electronics | Rating: 4.8 | AI Score: 19.8
2. Gaming Monitor
    Category: Electronics | Rating: 4.7 | AI Score: 19.7
3. Bluetooth Headphones
    Category: Electronics | Rating: 4.6 | AI Score: 19.6
\`\`\`

## 📸 Screenshots
![Terminal Output](images/terminal_output.png)
*(Ensure you upload your screenshot to the `images/` folder on GitHub)*

## 🎓 Learning Outcomes
* Applied theoretical DSA concepts (Heaps, HashMaps) to a real-world software engineering problem[cite: 1].
* Learned how e-commerce platforms like Amazon and Flipkart structure candidate generation and ranking logic[cite: 1].
* Improved modular programming and object-oriented design in Python[cite: 1].