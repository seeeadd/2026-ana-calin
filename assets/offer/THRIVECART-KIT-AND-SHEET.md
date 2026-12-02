# The Exit Lab buyers: Kit tag and the sales Sheet (ThriveCart)

Checkout stays a link: every Join button on /program/ and /join/ opens
`https://creatingowners.thrivecart.com/the-exit-lab/` with the buyer's name and email filled in when we know them and
`utm_content` set per button. This file is about what happens after someone pays.

Two settings, both in Ana's own accounts. Nobody sends a key or secret word in chat: Ana (or Sean, signed in as her)
pastes them where the steps say.

## 1. Tag every buyer in Kit (most important, 10 minutes)

Why: without it, buyers keep getting the "doors close" emails until Dec 24.

**A. Connect Kit to ThriveCart (once)**
1. ThriveCart > Settings > Integrations > Autoresponders > **ConvertKit** (Kit's old name) > Connect.
2. Paste Ana's Kit API key there (Kit > Settings > Developer > API key). Save.

**B. The tag**
1. Kit > Grow > Subscribers > Tags: create `ep_lab_buyer` (every Exit Lab buyer).
2. Optional, if Ana wants to tell the two plans apart: `ep_lab_full` and `ep_lab_2pay` (the same names the old Stripe
   webhook used, so nothing gets duplicated).

**C. The rule in ThriveCart**
1. ThriveCart > Products > The Exit Lab > edit > **Behavior** (sometimes called "Rules") > Add rule.
2. "If the customer purchases" **The Exit Lab** (the main product) > action **ConvertKit: add tag** > `ep_lab_buyer`.
3. Add a second rule: "If the customer is refunded" > **ConvertKit: remove tag** > `ep_lab_buyer`.
4. If you made the plan tags, add one rule per pricing option (pay in full > `ep_lab_full`, 2 payments > `ep_lab_2pay`)
   where ThriveCart offers the pricing option in the rule. If it doesn't, keep only `ep_lab_buyer`: the Sheet below
   still shows each buyer's plan.
5. Save the product.

**D. Stop the sales emails for buyers (in Kit)**
1. Every remaining Exit Lab sales broadcast (doors close, last day): add the filter **"Subscriber does not have tag
   `ep_lab_buyer`"** before scheduling it.
2. Every sales sequence or automation: add **Tag added `ep_lab_buyer` > Remove from sequence** (or end the automation),
   and, when the onboarding emails exist, **> Add to sequence "Exit Lab welcome"**.

**E. Test**
1. ThriveCart > the product > turn on **Test mode** (Settings > test mode, or the product's own test toggle).
2. Buy with ThriveCart's test card and a test email address of Ana's.
3. In Kit, that subscriber should have `ep_lab_buyer` within a minute. Remove the test subscriber after.
4. Turn test mode off.

## 2. Every sale in the Sheet (optional, 10 minutes)

Why: one place where Ana and the team can see who bought, which plan, the second payments and any refund. It writes to
the same Google Sheet as the sign-ups and the survey, in a new tab, "Exit Lab sales".

1. Open the Sheet's **Extensions > Apps Script**. Replace the code with the current `tools/survey-sheet.gs` from the repo
   (it now has a ThriveCart part; keep your existing `KEY` line as it is).
2. ThriveCart > **Settings > API & Webhooks > ThriveCart order validation**: copy the **secret word** shown there.
   In the script, paste it into `var TC_SECRET = '...'` (only there, never in chat or email). Save.
3. Apps Script: **Run > testThrivecart** once. An "Exit Lab sales" tab appears with a TEST row. Delete that row.
4. **Deploy > Manage deployments > edit > Version: New version > Deploy**. The Web app URL stays the same (it ends in
   `/exec`).
5. ThriveCart > **Settings > API & Webhooks > Webhooks & notifications > Add webhook**: paste that Web app URL. Save.
6. Test again with a test-mode purchase (step 1E). The order should appear in "Exit Lab sales" with `mode` = test.
   Delete the test row.

What the tab shows, one row per order (a retried webhook or a later payment updates the same row, so nothing is counted
twice): order id, first seen, last event, test or live, name, email, product, total, currency, payments received (the
2-payment plan's second payment counts it up to 2), refunded, affiliate.

Only orders whose product name contains "Exit Lab" are written; Ana's other ThriveCart products are ignored.

**If ThriveCart refuses the URL** (some webhook senders don't accept the redirect Google's Web apps answer with): tell
Claude, and the same thing goes through a small endpoint on the site (`/api/thrivecart-webhook/`, the way the old
Stripe webhook worked), which answers ThriveCart directly and passes the order to this Sheet.

## Things to check with a real test order

- The field names ThriveCart sends (`order[total_str]`, `customer[email]` and so on) are its documented ones. If a column
  stays empty after the test purchase, open Apps Script > Executions to see what arrived, and the field can be renamed
  in `thrivecart()` in one line.
- ThriveCart's own receipt email and its customer area already work without any of this.
