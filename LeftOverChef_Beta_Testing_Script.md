# LeftOverChef Beta Testing Script

**Application URL:** https://recipe-finder-edda5dad7dbc.herokuapp.com

**Objective:** This script will guide you through testing the core features of LeftOverChef, a recipe-finding application that helps reduce food waste by suggesting recipes based on ingredients you already have.

**Important Notes:**
* Follow each step carefully and in order
* Answer all questions as you go
* Take notes of any bugs, errors, or unexpected behavior
* If something doesn't work, note what happened and continue to the next section

---

## Section 1: Account Creation & Login

**Step 1.1: Access the Application**

1. Go to https://recipe-finder-edda5dad7dbc.herokuapp.com
2. You should see the LeftOverChef welcome page with "Welcome back" and "Sign in to continue cooking smarter"

Were you able to see the login page?

If not, what did you see?


**Step 1.2: Test Google Login (Optional)**

1. Click on the "Continue with Google" button
2. Follow the Google authentication prompts
3. Sign in with a Google account of your choice

Were you able to sign in with Google?

If not, what error message did you receive?


**Step 1.3: Create a New Account with Username/Password**

1. If you successfully logged in with Google, sign out first
2. On the login page, click "Sign up" at the bottom where it says "Don't have an account? Sign up"
3. Create an account with the following credentials:
   * Username: betatester01
   * Email: betatester01@example.com
   * Password: TestPassword123!

Were you able to create an account?

If not, what happened?


**Step 1.4: Login with Username/Password**

1. If you just created an account, you should be logged in automatically
2. If not, enter the credentials:
   * Username: betatester01
   * Password: TestPassword123!
3. Click the green "Sign In" button

Were you successfully logged in?

What page did you land on after logging in?

Any comments on the login/signup process?


---

## Section 2: Home Page & Navigation

**Step 2.1: Explore the Home Page**

1. After logging in, you should see the LeftOverChef home page
2. The page should display:
   * Navigation bar at the top with: Home, My Pantry, Recipes, Messages (with possible notification badge), Profile
   * Your username in the top right corner (should show "YOYOYOYO" or your username)
   * A hero section with "Turn leftovers into delicious meals"
   * Two buttons: "Start Cooking" and "Learn More"
   * Three feature cards below: "Smart Recipe Matching", "Expiration Tracking", "Save Favorites"

Were you able to see all these elements?

If not, what was missing?


**Step 2.2: Test Navigation**

1. Click on each navigation item in the top menu:
   * Click "Home" - should stay on or return to the home page
   * Click "My Pantry" - should take you to the pantry page
   * Click "Recipes" - should take you to the recipes page
   * Click "Messages" - should take you to the messages page
   * Click "Profile" - should take you to your profile page

Were you able to navigate to all pages?

Did any navigation links not work? If so, which ones?

Any comments on the navigation?


---

## Section 3: My Pantry - Adding Ingredients

**Step 3.1: Access My Pantry**

1. Click on "My Pantry" in the navigation bar
2. You should see:
   * Page title: "My Pantry"
   * Subtitle: "Track your ingredients and reduce food waste"
   * A red alert box showing "Ingredients Expiring Soon" (may show 0 or 7 items depending on existing data)
   * A search bar with "Search ingredients by name..."
   * A dropdown filter for "All Tags"
   * A green "+ Add Item" button
   * Three stat cards showing: Total Items, Expiring Soon, Categories
   * Ingredient cards below (may be empty if new account)

Were you able to see the My Pantry page with these elements?

If not, what did you see?


**Step 3.2: Add Ingredients to Your Pantry**

1. Click the green "+ Add Item" button
2. A form should appear. Fill in the following information for the first ingredient:
   * Ingredient Name: Butter
   * Quantity: 3
   * Unit: sticks
   * Category: Dairy
   * Expiration Date: Select tomorrow's date
3. Click "Add to Pantry" or "Save" button

Were you able to add Butter to your pantry?

Did the ingredient appear on the page?

If not, what happened?


**Step 3.3: Add More Ingredients**

Add the following ingredients one by one using the "+ Add Item" button:

Ingredient 2:
* Name: boneless skinless Chicken Breast Halves
* Quantity: 2
* Unit: lbs
* Category: Protein
* Expiration Date: Select a date 1 day from today

Ingredient 3:
* Name: Chocolate
* Quantity: 3
* Unit: cups
* Category: Other
* Expiration Date: Select a date 1 day from today

Ingredient 4:
* Name: white beans
* Quantity: 2
* Unit: cans
* Category: (select appropriate category)
* Expiration Date: Select a date 1 day from today

Ingredient 5:
* Name: beans
* Quantity: 2
* Unit: lbs
* Category: (select appropriate category)
* Expiration Date: Select a date 1 day from today

Ingredient 6:
* Name: tofu
* Quantity: 2
* Unit: blocks
* Category: Protein
* Expiration Date: Select a date 1 day from today

Ingredient 7:
* Name: broccoli
* Quantity: 2
* Unit: heads
* Category: Vegetables (if available)
* Expiration Date: Select today's date

Were you able to add all 7 ingredients?

Do all ingredients display correctly with their quantities, categories, and expiration dates?

If any failed to add, which ones and what error did you receive?


**Step 3.4: Verify Pantry Statistics**

1. Look at the three stat cards at the top of the My Pantry page
2. They should now show:
   * Total Items: 8 (or the number of items you successfully added)
   * Expiring Soon: 7 (items expiring in the next 3 days)
   * Categories: 4 (or the number of different categories)

Do the statistics match your added ingredients?

If not, what numbers do you see?


**Step 3.5: Check Expiring Soon Alert**

1. At the top of the My Pantry page, look at the red "Ingredients Expiring Soon" alert box
2. It should list the ingredients with their expiration dates (e.g., "Butter - -2 days", "boneless skinless Chicken Breast Halves - 1 day", etc.)
3. There should be a green "Find Recipes" button on the right

Does the expiring soon section show the correct ingredients?

Are the expiration time frames accurate?

If not, what do you see?


**Step 3.6: Test Ingredient Search**

1. In the search bar at the top, type "Chocolate"
2. Only the Chocolate ingredient card should be visible

Did the search filter work correctly?

3. Clear the search and type "chicken"

Did it find the chicken ingredient?

4. Clear the search and type some gibberish like "asdfghjkl"

What happened? Did you see a "no results" message?


**Step 3.7: Test Category Filter**

1. Click on the "All Tags" dropdown
2. Select "Dairy"
3. Only Butter should be visible

Did the filter work correctly?

4. Select "Protein"

Did it show only the protein items (Chicken, tofu)?

5. Select "All Tags" to see all ingredients again

Any comments on the search and filter functionality?


**Step 3.8: Test "Find Recipes" from Ingredient Card**

1. Find the "Butter" ingredient card
2. Click the green "Find Recipes" button on that card
3. You should be redirected to the Recipes page

Were you redirected to the Recipes page?

If so, what recipes were shown?


**Step 3.9: Test Removing an Ingredient**

1. Go back to "My Pantry"
2. Find the "broccoli" ingredient card
3. Click the "Remove" button (trash icon)
4. The broccoli card should disappear

Were you able to remove the broccoli ingredient?

Did the Total Items stat decrease by 1?


**Step 3.10: Try to Break the Pantry**

Now try to add invalid or unusual ingredients:
1. Try to add an ingredient with no name (leave it blank)
2. Try to add an ingredient with a negative quantity
3. Try to add an ingredient with a past expiration date
4. Try to add an ingredient with special characters in the name (!@#$%)

Were you able to create any of these invalid ingredients?

If yes, what happened? Did they appear in your pantry?

Did you receive any error messages?

If so, what did they say?

Any comments about the My Pantry functionality?


---

## Section 4: Recipes - Finding & Viewing Recipes

**Step 4.1: Access the Recipes Page**

1. Click on "Recipes" in the navigation bar
2. You should see:
   * Page title: "Recipe Ideas"
   * Subtitle: "Find delicious recipes using your leftover ingredients"
   * A search bar: "Search recipes by name..."
   * If you're an admin, an "Import Recipes" button
   * Two stat cards: "Total Recipes" and "Recipes You Can Make"
   * Recipe cards in a grid below

Were you able to see the Recipes page?

How many total recipes are shown?

How many recipes can you make (based on your pantry)?


**Step 4.2: Examine Recipe Cards**

1. Look at the recipe cards displayed
2. You should see recipes like "Chocolate Cheesecake", "Creamy Garlic Chicken", "Baked Mac and Cheese", etc.
3. Each card should show:
   * Recipe image (or a placeholder icon)
   * Recipe name
   * A green badge showing ingredient matches (e.g., "2/12 ingredients available (17%)")
   * A preview of up to 5 ingredients (with matching ingredients highlighted in green)
   * Total ingredient count
   * A "View Recipe" button

Do the recipe cards display all this information?

Are any recipe cards highlighted with a green border (indicating you can make them)?

If so, which recipes?


**Step 4.3: Verify Ingredient Matching**

1. Find the "Chocolate Cheesecake" recipe
2. It should show "2/12 ingredients available" (Chocolate and possibly Butter if you haven't removed it)
3. The Chocolate ingredient in the list should be highlighted in green/bold

Does the Chocolate Cheesecake show the correct number of matching ingredients?

Are the matching ingredients highlighted?

4. Find the "Creamy Garlic Chicken" recipe
5. It should show "2/13 ingredients available" (boneless skinless Chicken Breast Halves and possibly others)

Does it show the correct match count?


**Step 4.4: View Recipe Details**

1. Click the "View Recipe" button on "Chocolate Cheesecake"
2. A modal (popup) should appear with:
   * Recipe title: "Chocolate Cheesecake"
   * Recipe image
   * "Ingredients" section showing a table with quantities and ingredient names
   * Matching ingredients marked with a green checkmark
   * "Instructions" section with cooking steps

Did the modal open correctly?

Can you see the full ingredients list and instructions?

Are your matching ingredients marked with green checkmarks?

3. Close the modal by clicking the X button or clicking outside the modal

Were you able to close the modal?

4. Try opening another recipe like "Creamy Garlic Chicken" or "Baked Mac and Cheese"

Did the modal update with the new recipe information?


**Step 4.5: Test Recipe Search**

1. In the search bar at the top, type "Chocolate"
2. Only recipes with "Chocolate" in the name should be visible

Did the search work correctly?

Which recipes were shown?

3. Clear the search and type "chicken"

Did it show chicken-related recipes?

4. Search for something that doesn't exist like "Pizza Supreme Ultimate"

Did you see an empty state message?

What did it say?

5. Clear the search to see all recipes again


**Step 4.6: Test Expiring Ingredients Recipe Finding**

1. Go back to "My Pantry"
2. In the red "Ingredients Expiring Soon" alert box, click the green "Find Recipes" button
3. You should be taken to the Recipes page

Were you redirected to the Recipes page?

Did it show recipes that use your expiring ingredients?


**Step 4.7: Try to Break the Recipe Page**

1. Try searching with special characters: !@#$%^&*
2. Try searching with very long text (100+ characters)
3. Try rapidly clicking "View Recipe" on multiple recipes

Did any of these actions cause errors or unexpected behavior?

If yes, what happened?

Any comments about the Recipes functionality?


---

## Section 5: Messages - Notifications & Alerts

**Step 5.1: Access Messages**

1. Click on "Messages" in the navigation bar
2. You should see:
   * Page title: "Messages" with an envelope icon
   * Subtitle: "Connect with other chefs and coordinate recipe sharing"
   * A green "+ New Message" button
   * A list of message threads/conversations
   * You should see a conversation from "Leftover Chef" (system account)

Were you able to see the Messages page?

Do you see a message from "Leftover Chef"?

Is there a red notification badge showing unread messages?


**Step 5.2: View System Alert Messages**

1. Click on the "Leftover Chef" message thread
2. You should see ingredient expiration alerts that say:
   * "Ingredient Expiration Alert"
   * "You have X ingredients that are about to expire:"
   * A list of expiring ingredients with their quantities and expiration dates
   * "Visit your pantry to manage these ingredients before they expire!"
   * Timestamps for each message

Were you able to see the expiration alert messages?

Do the alerts show the correct ingredients that are expiring?

Do the expiration dates match what you entered in your pantry?


**Step 5.3: Check Message Count**

1. Look at the messages listed
2. You should see at least 1-2 messages from "Leftover Chef" with ingredient expiration alerts

How many messages do you see?

Are they sorted by most recent first?


**Step 5.4: Test New Message Feature**

1. Click the green "+ New Message" button
2. A form or modal should appear to compose a new message

Did a new message composition area appear?

If so, what fields are available?

3. Try to send a message to another user (if this feature is available):
   * To: (enter a username or select a user)
   * Message: "Hello! Testing the messaging feature."

Were you able to send a message?

If not, what happened?


**Step 5.5: Navigate Back to Messages List**

1. Click the back arrow or navigate back to the Messages list view
2. You should see all your message threads

Were you able to return to the message list?


**Step 5.6: Try to Break the Messages**

1. Try to send a blank message
2. Try to send a message with 1000+ characters
3. Try to send a message with special characters and emojis: 🍕🍔😊!@#$%

Did any of these cause errors?

Were you able to create invalid messages?

If yes, what happened?

Any comments about the Messages functionality?


---

## Section 6: Profile - User Information & Stats

**Step 6.1: Access Profile Page**

1. Click on "Profile" in the navigation bar (or click your username in the top right)
2. You should see:
   * Your username in large text (e.g., "YOYOYOYO")
   * Your email address
   * "Member since [date]"
   * A bio or description (e.g., "Hello", "I like chicken")
   * A "Settings" button (gear icon)
   * Four stat cards showing:
     * Recipes Cooked: 47 (or your actual number)
     * Ingredients Saved: 156 (or your actual number)
     * Waste Reduced: X lbs
     * Favorite Recipes: X (number)
   * Three tabs: "Saved Recipes", "Activity", "Achievements"
   * Under "Saved Recipes" tab: recipe cards for your favorited recipes

Were you able to see the Profile page with all these elements?

What stats are displayed for your account?

If this is a new account, are the stats at 0 or showing sample data?


**Step 6.2: View Saved Recipes**

1. Make sure you're on the "Saved Recipes" tab
2. You should see recipe cards for any recipes you've saved/favorited
3. Each recipe card should show:
   * Recipe image
   * Recipe name
   * Cooking time (e.g., "20 min")
   * Difficulty level badge (e.g., "Easy", "Medium")

Do you see any saved recipes?

If so, which ones? (e.g., "Veggie Buddha Bowl", "Quick Tomato Pasta", "Chicken Stir Fry")

If this is a new account and you haven't saved any recipes yet, what do you see?


**Step 6.3: Save a Recipe (if feature exists)**

1. Go back to the "Recipes" page
2. Open a recipe modal (e.g., "Chocolate Cheesecake")
3. Look for a "Save" or "Favorite" button (heart icon or similar)
4. Click it to save the recipe

Were you able to find a save/favorite button?

If yes, did clicking it save the recipe?

5. Go back to your Profile page and check the "Saved Recipes" tab

Does the recipe you just saved now appear here?

Did the "Favorite Recipes" stat increase by 1?


**Step 6.4: Explore Activity Tab**

1. Click on the "Activity" tab on your profile
2. This should show your recent activity/history

What information is displayed in the Activity tab?

If nothing is shown, does it display an empty state message?


**Step 6.5: Explore Achievements Tab**

1. Click on the "Achievements" tab
2. This should show any badges, milestones, or achievements you've earned

What is displayed in the Achievements tab?

Are there any achievements shown?

If so, what are they?


**Step 6.6: Access Settings**

1. Click the "Settings" button (gear icon) on your profile
2. You should be taken to a settings page or see a settings modal

Were you able to access Settings?

What options are available in Settings?

3. Look for options to:
   * Change your username
   * Change your email
   * Update your bio/description
   * Change password
   * Notification preferences
   * Dietary restrictions
   * Other preferences

Which settings options are available?


**Step 6.7: Update Profile Bio**

1. In Settings (or directly on the profile if editable), try to update your bio/description
2. Change it to: "I love cooking with leftovers and reducing food waste!"
3. Save the changes

Were you able to update your bio?

Does the new bio appear on your profile?


**Step 6.8: Try to Break the Profile**

1. Try to set your bio to 10,000 characters
2. Try to change your username to blank or special characters only (###)
3. Try to change your email to an invalid format (notanemail)

Were you able to save any invalid profile information?

If yes, what happened?

Did you receive validation error messages?

Any comments about the Profile functionality?


---

## Section 7: Cross-Feature Integration Testing

**Step 7.1: Test Pantry → Recipes Flow**

1. Go to "My Pantry"
2. Add a new ingredient: Cream Cheese, Quantity: 1, Unit: package, Category: Dairy, Expiration: Tomorrow
3. Click "Find Recipes" from the Cream Cheese ingredient card
4. Check if the Recipes page now shows different/more matching recipes

Did adding Cream Cheese increase your recipe matches?

Which recipes now show a higher match percentage?


**Step 7.2: Test Recipe → Pantry Awareness**

1. On the Recipes page, note which recipe has the highest match percentage
2. Go to "My Pantry" and remove one of the matching ingredients
3. Go back to "Recipes"

Did the match percentage decrease for recipes that used that ingredient?

Did the "Recipes You Can Make" stat change?


**Step 7.3: Test Expiration Alert System**

1. Go to "My Pantry"
2. Note how many items are in "Expiring Soon"
3. Go to "Messages" and check the Leftover Chef alerts

Do the expiring ingredients in Messages match the ones in your Pantry?

4. Go back to "My Pantry" and remove an expiring ingredient
5. Wait a moment, then check if a new message alert appears (you may need to refresh)

Did the system send a new alert or update the existing one?


**Step 7.4: Test Data Persistence**

1. Add a new ingredient to your pantry: Eggs, Quantity: 12, Category: Protein, Expiration: 5 days from today
2. Navigate to each page: Home → Recipes → Messages → Profile
3. Return to "My Pantry"

Is the Eggs ingredient still there?

Did your data persist across page navigation?


**Step 7.5: Test Mobile Responsiveness (if possible)**

1. If you're on a desktop, resize your browser window to mobile size (narrow width)
2. OR open the app on a mobile device
3. Navigate through: Home → My Pantry → Recipes → Messages → Profile

Does the layout adapt properly to mobile screen sizes?

Are all buttons and text readable on mobile?

Can you access all features on mobile?

Any layout issues on mobile?


---

## Section 8: Account Management & Logout

**Step 8.1: Logout**

1. Click on your username or profile icon in the top right
2. Look for a "Logout" or "Sign Out" option
3. Click it

Were you able to find the logout option?

Where was it located?

4. After clicking logout, you should be redirected to the login page or home page

Were you successfully logged out?

What page did you land on after logout?


**Step 8.2: Verify Logout**

1. Try to access https://recipe-finder-edda5dad7dbc.herokuapp.com/dashboard/pantry/ directly
2. OR try clicking "My Pantry" from the home page

Were you redirected to the login page?

If not, were you still able to access your pantry while logged out?


**Step 8.3: Log Back In**

1. Log back in with your test account credentials:
   * Username: betatester01
   * Password: TestPassword123!

Were you able to log back in successfully?

Is all your data still there (ingredients, saved recipes, etc.)?


**Step 8.4: Test "Forgot Password" (if available)**

1. Log out again
2. On the login page, look for a "Forgot password?" link
3. Click it

Is there a password reset feature?

If yes, what happens when you click it?

Does it ask for your email?

(Don't actually reset your password unless you want to test the full flow)


---

## Section 9: Additional Testing & Edge Cases

**Step 9.1: Test with Empty Pantry**

1. Go to "My Pantry"
2. Remove all ingredients from your pantry
3. Go to "Recipes"

What does the "Recipes You Can Make" stat show?

Are any recipes still highlighted as makeable?

Does the page handle an empty pantry gracefully?


**Step 9.2: Test with Many Ingredients**

1. Add 20+ ingredients to your pantry (you can use quick/simple names: ing1, ing2, etc.)
2. Check if the Pantry page handles many items well

Does the page load quickly with many ingredients?

Is the layout still clean and organized?

Does pagination or scrolling work properly?


**Step 9.3: Test Special Characters**

1. Try adding an ingredient with special characters in the name: "Jalapeño Peppers"
2. Try adding an ingredient with numbers: "7-Grain Bread"
3. Try adding an ingredient with apostrophes: "Campbell's Soup"

Were you able to add these ingredients?

Do they display correctly?

Can you search for them?


**Step 9.4: Test Browser Back Button**

1. Navigate: Home → My Pantry → Recipes → Profile
2. Click the browser back button multiple times

Does the back button work correctly?

Does it take you through your navigation history?

Any errors or broken pages?


**Step 9.5: Test Rapid Clicking**

1. Go to "Recipes"
2. Rapidly click "View Recipe" on the same recipe multiple times

Did multiple modals open?

Did it cause any errors?


**Step 9.6: Test Long Sessions**

1. Leave the application open for 5-10 minutes without interacting
2. Then try to add an ingredient or perform an action

Were you still logged in?

Did the action work?

Were you logged out due to inactivity?


---

## Section 10: Overall User Experience & Feedback

**Step 10.1: Visual Design & Aesthetics**

Rate the following on a scale of 1-5 (1=Poor, 5=Excellent):

Overall visual design: ____

Color scheme (green/brown theme): ____

Readability of text: ____

Quality of images/icons: ____

Consistency across pages: ____

Any comments on the visual design?


**Step 10.2: Usability & Navigation**

Rate the following on a scale of 1-5:

Ease of navigation: ____

Clarity of button labels: ____

Intuitiveness of features: ____

Speed/responsiveness of the app: ____

Was anything confusing or hard to find?

Did you get lost at any point?


**Step 10.3: Feature Completeness**

Based on the app's purpose (reducing food waste by finding recipes for leftover ingredients):

Does the app achieve its core goal? (Yes/No)

What features did you find most useful?

What features are missing that you expected?

Would you actually use this app in real life? Why or why not?


**Step 10.4: Bugs & Issues Summary**

List all bugs or issues you encountered:

1.

2.

3.

(Continue as needed)

Which bug was the most severe?


**Step 10.5: Suggestions for Improvement**

What would make this app better?

Any features you'd like to see added?

Any features that should be removed or simplified?


**Step 10.6: Final Comments**

Overall, what did you think of LeftOverChef?

Would you recommend it to a friend?

Any other feedback, comments, or observations?


---

## How to Report Your Findings

Please compile all your answers and submit them to the development team via:
* Email: [team email address]
* Google Form: [link if applicable]
* Shared document: [link if applicable]

Include:
1. All answers to the questions throughout this script
2. Screenshots of any bugs or issues
3. Your browser and device information (e.g., Chrome on Windows, Safari on iPhone)
4. Any additional observations not covered by this script

Thank you for beta testing LeftOverChef! Your feedback is invaluable in helping us reduce food waste and make cooking easier for everyone!
