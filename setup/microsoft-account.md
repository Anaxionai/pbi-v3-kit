# Your Microsoft account for the Power BI service and Fabric

From week 20 (P11) you publish SalesBoard to the Power BI service, secure it and refresh it; in P12 you build a Fabric lakehouse; in capstone 3 you publish your capstone. All of it costs you **nothing**. This page sets up the account you need, on **day 1 of week 20** (P11 task 8), and says what to do if a step is refused.

There are two routes:

| Route | What you use | When |
|---|---|---|
| **B: your own Azure directory** (the course's route) | Your own Azure free account, a user you create in its Microsoft Entra directory, and that user's 60-day Fabric trial | Every student starts here |
| **A: Desktop only** | Power BI Desktop and DuckDB on your laptop, no service | If any step of route B is refused and the fixes below do not help |

Route A is a full route, not a penalty: every service task in P11, P12 and capstone 3 has a line in its brief that starts `Desktop-only route:` and says what you do instead and which evidence passes the task.

Every fact below was read on Microsoft's pages on 25 November 2026; each section names its page, and all of them are listed at the end. Microsoft changes these screens often. If a screen looks different, follow the meaning of the step, and tell your mentor what you saw.

## Why you need a new user at all

The Power BI service and Fabric do not accept a personal email address. Microsoft's sign-up page says: "To sign up for the Power BI service, you need a work or school email account. You can't use consumer email accounts (for example, Gmail or Hotmail) directly." (Microsoft Learn, "Sign up or purchase Power BI as an individual", updated 24 March 2026.)

Microsoft documents a way round this for people without a work account: open an Azure free account with your personal email, create a user in the Microsoft Entra directory (a list of an organisation's users) that comes with it, and sign in to Fabric as that user. (Microsoft Learn, "Start a Microsoft Fabric free trial with a personal email", dated 27 February 2026, updated 8 April 2026, re-read 25 November 2026.) Route B follows that page.

## Before day 1 of week 20

Have these ready:

- **A personal email address** (Gmail, Outlook.com or similar) that you can open now.
- **Your phone**, with the number you will give Microsoft. Microsoft sends a code to it.
- **A credit or debit card in your name that is not prepaid**, enabled for online and international payments. Azure uses the phone and the card **only to check who you are**. Azure's page says: "We'll never charge you unless you decide to move to pay-as-you-go pricing." It may place "a one-dollar (or equivalent) temporary authorization charge" on the card, which is released. (azure.microsoft.com, "Azure free account", read 25 November 2026.) If you do not have such a card, talk to your mentor in week 19; do not borrow one.
- **Microsoft Authenticator** on your phone, from Google Play or the App Store (publisher Microsoft Corporation): https://www.microsoft.com/en-in/security/mobile-authenticator-app
- **A password manager** or a private notebook for two new passwords. Never put a password in a file in any repository.
- **Power BI Desktop** up to date (Microsoft Store, **Library**, **Get updates**).

## Route B, step 1: open your Azure free account

1. Open https://azure.microsoft.com/pricing/purchase-options/azure-account and select **Try Azure for free**.
2. Sign in with your personal email. If it is not a Microsoft account yet, select **Create one** (or **Sign up**) and follow the prompts: email, a new password, the code Microsoft emails you.
3. Fill in the **profile**: choose **India** as the country (it must match your card's billing address), your name, and your phone number. Verify the phone with the code Microsoft sends.
4. Enter your card for **identity verification**. Select **Sign up**.
5. Wait until the Azure portal opens at https://portal.azure.com, with "Welcome to Azure!" or the portal's home page.

What you get, from Azure's page today: USD 200 of credit to use within 30 days, 12 months of some services free, and 65+ always-free services. **The course uses none of the credit**: Fabric's trial is not billed to Azure. Create nothing else in Azure.

Check it: in the Azure portal, search for **Microsoft Entra ID** and open it. The **Overview** page shows your directory's **Primary domain**, a name ending in `.onmicrosoft.com`, for example `ashakumar123.onmicrosoft.com`. Write it down: this is `<directory>` below. You are this directory's Global Administrator.

If you already had an Azure account with this email before: sign in with it and go on to step 2. The Fabric page says an existing Azure account works too.

## Route B, step 2: create your Fabric user in Microsoft Entra ID

You now create the user that signs in to Power BI and Fabric. (Microsoft Learn, "Start a Microsoft Fabric free trial with a personal email", section "Create a user in Microsoft Entra ID"; and "How to create, invite, and delete users", updated 15 June 2026.)

1. In the Azure portal, search for and open **Microsoft Entra ID**.
2. In the left menu, expand **Manage** and select **Users**.
3. Select **New user**, then **Create new user**.
4. On the **Basics** tab:
   - **User principal name**: type your course id (your GitHub username in lower case), for example `asha-k`. Keep the domain after `@`: it is your directory's `.onmicrosoft.com` name.
   - **Display name**: your name and `(course)`, for example `Asha K (course)`.
   - **Password**: keep **Auto-generate password** ticked, and copy the password into your password manager now.
   - **Account enabled**: keep it ticked.
5. Select **Review + create**, then **Create**. You do not need roles or other properties.
6. Open **Users** again and copy the new user's **user principal name**, for example `asha-k@ashakumar123.onmicrosoft.com`. This is `<your-id>@<directory>.onmicrosoft.com`, your **Fabric user**.

Check it: the **Users** list shows two users: you (the account owner) and your Fabric user.

## Route B, step 3: sign in to Fabric and set up Microsoft Authenticator

1. Open a **private browser window** (Ctrl+Shift+N in Edge or Chrome), so your personal account does not get in the way.
2. Go to https://app.fabric.microsoft.com.
3. Sign in with your Fabric user's user principal name and the generated password.
4. Microsoft asks you to **set a new password**. Choose a strong one and save it in your password manager.
5. Microsoft asks for **more information** to protect the account: this is multi-factor sign-in (a second proof after the password), which new directories require from the first sign-in. Choose **Microsoft Authenticator**:
   - in the Authenticator app on your phone, add a **Work or school account** and scan the QR code on the screen;
   - approve the test notification: type the number shown on the screen into the app.
   Microsoft's security defaults page: users register with Microsoft Authenticator notifications; codes from the app (or any authenticator app that makes 6-digit codes) work at later sign-ins. (Microsoft Learn, "Configure security defaults for Microsoft Entra ID", updated 16 October 2026.)
6. Complete any other prompt, such as your country. You land on the Fabric home page. Microsoft gives the user a free Fabric licence, **Fabric (Free)**, at this first sign-in.

Check it: select your profile picture at the top right (the **Account manager**). It shows your Fabric user's name and the licence **Fabric (Free)** (or "Free").

## Route B, step 4: start the 60-day Fabric trial (day 1 of week 20)

Start it on day 1 of week 20, not earlier: the trial lasts 60 days and must last until the end of the course.

1. In Fabric, select your profile picture at the top right to open the **Account manager**.
2. Select **Free trial** (it may say **Start trial**).
3. If asked, agree to the terms and select **Start trial**.
4. In **Activate your 60-day free Fabric trial capacity**, open **Trial capacity region** and choose **Central India** (it may already be selected). Agree to the terms and select **Activate**.
5. A confirmation appears. Select **Fabric Home Page**.

What you get (Microsoft Learn, "Fabric trial capacity", updated 29 September 2026):

- a trial capacity for **60 days**, of size F4 or F64 (4 or 64 capacity units), with you as its Capacity administrator;
- a **Power BI individual trial** with it, which gives you what a Premium Per User licence gives (publishing, sharing, refresh) while the trial lasts;
- up to 1 TB of storage in OneLake.

What you do not get: **Copilot and AI experiences do not work on a trial capacity.** The course never needs them.

Central India runs every Fabric workload (Microsoft Learn, "Fabric region availability", updated 17 November 2026).

Check it: open the Account manager again. It shows **Trial status** with the days left, about `60 days left`.

## Route B, step 5: create your workspace

1. In Fabric, select **Workspaces** in the left bar, then **New workspace** at the bottom of the pane that opens.
2. **Name**: `salesboard-<your-id>`, for example `salesboard-asha-k`.
3. Expand **Advanced**. Under **Workspace type** (it may say **License mode**), choose **Trial** (it may say **Fabric Trial**).
4. Select **Apply**.

(Microsoft Learn, "Create a workspace", updated 17 February 2026.)

Check it: the workspace opens and is empty, and **Workspace settings > Workspace type** (or **License info**) says Trial.

Then sign in to **Power BI Desktop** with the same Fabric user: select **Sign in** at the top right of Desktop and use `<your-id>@<directory>.onmicrosoft.com`. P11 task 9 publishes SalesBoard to this workspace.

Write in your task's evidence: your Fabric user's name (never its password), the workspace name, the region, and the trial's days left. Never commit a screenshot that shows a password, a QR code or a recovery code.

**A second workspace in P12.** P12 (ProfitView on Fabric) makes its own workspace, `profitview-<your-id>`, for example `profitview-asha-k`, in the same way (steps 1 to 4 above, workspace type **Trial**), when P12 task 7 says so. Its lakehouse, notebook, pipeline and Direct Lake model live there, and P12 task 12 deletes that whole workspace at the end. `salesboard-<your-id>` stays for capstone 3. Do not create the second workspace earlier.

## When a step is refused

| Where | What you see | What to do |
|---|---|---|
| Azure sign-up | The card is declined, or "We could not verify your card" | Check that the card is not prepaid and that online and international payments are on (in your bank's app). Try once more, or with another card in your name. Do not try many times in one day: Microsoft may block the sign-up. Still refused: tell your mentor and go to route A |
| Azure sign-up | The phone code does not arrive | Choose the voice call option if offered, or try again in 10 minutes. Check that the country code is +91 |
| Azure sign-up | "You are not eligible for an Azure free account" or "free account already used" | You (your email, phone or card) had a free account before. If you can still sign in to that Azure account, use it: go to step 2. If not, tell your mentor and go to route A. Do not upgrade to pay-as-you-go |
| Microsoft Entra ID | No **New user** button, or "You do not have access" | You are in someone else's directory. In the Azure portal select **Settings** (the gear), then **Directories + subscriptions**, and switch to your own directory (the `.onmicrosoft.com` name from step 1) |
| Fabric sign-in | "This account doesn't exist", or Microsoft asks for a work email | You typed your personal email. Sign in with the Fabric user's full name, `<your-id>@<directory>.onmicrosoft.com` |
| Fabric sign-in | You lost the phone or deleted Authenticator | Sign in to the Azure portal with your personal account (the directory owner), open **Microsoft Entra ID > Users**, select your Fabric user, then **Authentication methods**, and select **Require re-register multifactor authentication**. Sign in again and register the new phone |
| Fabric sign-in | You forgot the Fabric user's password | Same place: select the user, then **Reset password**, and sign in with the temporary password |
| Account manager | No **Free trial**, **Start trial** or **Trial status** | Trials may be switched off in your directory. As its owner you can switch them on: in the Azure portal, **Microsoft Entra ID > Roles and administrators**, select **Fabric Administrator**, **Add assignments**, and choose your Fabric user. Sign out of Fabric and in again. Open **OneLake catalog > Govern > Configurations > Tenant settings** (or the **Settings** gear, then **Admin portal**), turn on **Users can create Fabric items**, and under **Help and support settings** turn on **Users can try Microsoft Fabric paid features**. Then try step 4 again |
| Account manager | Still no trial | Microsoft's second way: in **My workspace**, try to create a Fabric item (for example **New item > Lakehouse**). If trials are allowed, Fabric offers to start one. If not, go to route A and tell your mentor |
| Starting the trial | **Start trial** is there but fails, or says the limit is reached | Microsoft writes that it "determines trial availability by region and tenant, and availability can change over time". Wait an hour and try once more; then go to route A and tell your mentor |
| Creating the workspace | No **Trial** workspace type | The trial is not active for this user. Check **Trial status** in the Account manager (step 4) |
| Power BI Desktop | Sign-in fails or asks you to buy a licence | Sign out of Desktop (top right), close it, open it again and sign in with the Fabric user, not your personal account |

If you switch to route A, write one line in your task's evidence: which step was refused and the exact message. Your mentor may also offer the centre's own fallback account; follow your mentor's steps if so.

## Route A: Desktop only

You do every task with Power BI Desktop and the tools on your laptop. No account, no trial, nothing to clean up.

- In each service task, follow the brief's line that starts `Desktop-only route:`. It says what you do instead and which evidence replaces the service evidence. Typical swaps:
  - **Row-level security**: test each role with **Modeling > View as** in Desktop and paste what each role sees.
  - **Refresh**: break a query on purpose, refresh in Desktop, paste the error text, fix it and refresh again, instead of the service's refresh history.
  - **Fabric layers (P12)**: build the `bronze/`, `silver/` and `gold/` layers as Parquet folders with DuckDB on your laptop (`local-lake/`), and point Power BI Desktop at the gold layer.
  - **Publishing**: show the report in Desktop at your demo, with the screenshots the brief asks for.
- The task's acceptance has a matching `Desktop-only route:` line: that evidence passes the task.
- In your gate walkthroughs, you explain what the service would do with your model, from your own `rls.md` and `refresh.md`.

## When the trial ends (about week 28)

A trial started on day 1 of week 20 ends 60 days later, in week 28. From Microsoft Learn, "Fabric trial capacity" (updated 29 September 2026):

- You see notices in Fabric before the end. **Trial status** in the Account manager counts the days.
- When the trial expires, your workspace goes back to the Pro type, and Fabric items that are not Power BI items (lakehouses, notebooks, pipelines) stop working. Their content stays in OneLake for **7 days**, then may be deleted.
- Your Power BI individual trial ends too. Without a paid licence you keep **My workspace** with the free licence; sharing and viewing reports in other workspaces need a paid licence.
- Microsoft "might restrict repeated or successive trial usage": do not count on a second trial.
- **Nothing is lost for the course**: your queries, measures, model and evidence are in your repository as text. Before week 28, make sure your capstone's demo does not depend on the service (record it, or demo from Desktop).

Your Azure credit ends 30 days after you opened the account. Azure then asks whether you want to move to pay-as-you-go: **do not**. Azure's page says the account and its services are then disabled, which is what you want; the course created nothing in Azure.

## Clean-up after the course (optional)

Do this after your final defence, only if you want to remove everything:

1. **Fabric**: in each workspace you still have (`salesboard-<your-id>`, and `profitview-<your-id>` if P12 task 12 did not delete it), select **Workspace settings**, then **Delete this workspace**. If the trial is still running, open the Account manager and select **Cancel trial**.
2. **Azure subscription**: in the Azure portal, open **Subscriptions**, select the subscription, then **Cancel subscription**. A free subscription can be deleted three days after you cancel it (**Delete subscription**). (Microsoft Learn, "Delete a Microsoft Entra tenant", section "Delete an Azure subscription".)
3. **The directory** (only after step 2 is done): sign in to https://entra.microsoft.com as the owner. Delete the Fabric user (**Entra ID > Users**, select it, **Delete user**). Remove the free Fabric licence product (**Microsoft Entra ID > Licenses > Self-service sign-up products**, select it, **Delete**). Then open **Microsoft Entra ID**, **Overview**, **Manage tenants**, tick your directory and select **Delete**. If a check fails, the page links to what to fix.
4. **Microsoft Authenticator**: remove the Fabric user's entry from the app.

Your personal Microsoft account (your email) is not deleted by any of this.

## Sources (read 25 November 2026)

- Start a Microsoft Fabric free trial with a personal email (Microsoft Learn; dated 27 February 2026, updated 8 April 2026): https://learn.microsoft.com/en-us/fabric/fundamentals/free-trial-account-personal-email
- Fabric trial capacity (Microsoft Learn; dated 12 August 2026, updated 29 September 2026): https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-trial
- Fabric region availability (Microsoft Learn; updated 17 November 2026): https://learn.microsoft.com/en-us/fabric/admin/region-availability
- Create a workspace (Microsoft Learn; updated 17 February 2026): https://learn.microsoft.com/en-us/fabric/fundamentals/create-workspaces
- Sign up or purchase Power BI as an individual (Microsoft Learn; updated 24 March 2026): https://learn.microsoft.com/en-us/power-bi/fundamentals/service-self-service-signup-purchase-for-power-bi
- How to create, invite, and delete users (Microsoft Learn; updated 15 June 2026): https://learn.microsoft.com/en-us/entra/fundamentals/how-to-create-delete-users
- Configure security defaults for Microsoft Entra ID (Microsoft Learn; updated 16 October 2026): https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults
- Fabric administration roles (Microsoft Learn): https://learn.microsoft.com/en-us/fabric/admin/roles
- Delete a Microsoft Entra tenant (Microsoft Learn; updated 25 March 2026): https://learn.microsoft.com/en-us/entra/identity/users/directory-delete-howto
- Azure free account (azure.microsoft.com): https://azure.microsoft.com/pricing/purchase-options/azure-account
- Microsoft Authenticator: https://www.microsoft.com/en-in/security/mobile-authenticator-app
