# Zoom: setup, emails and WhatsApp posts

Nothing here has been sent. Ana sends the emails from Kit. Meeting links never go in this repo (it is public).

## Setup
1. Ana confirms the account holds 500 people for 90 minutes, and that the VIP meeting is Fri Dec 11, 12:00 to 1:30 pm New York.
2. Vercel, project settings, Environment Variables (Production): `ZOOM_LIVE_URL` = the main link, `ZOOM_VIP_URL` = the VIP link. Then redeploy.
3. Open exitplan.howwegrowtoday.com/live and /vip-live. Each must open the right Zoom meeting.
4. In Zoom: waiting room on, mute on entry, only hosts share screens, cloud recording on, one co-host.

To change a meeting later: change the value in Vercel and redeploy. Every email, page and calendar keeps working.

## Emails
| # | When (New York) | Who | Kit filter |
|---|---|---|---|
| 1 | Mon Dec 7, 9 am | everyone registered | `ep_registered` |
| 2 | Tue Dec 8, 8 am | everyone registered | `ep_registered` |
| 3 | Dec 8, 11:45 am | everyone registered | `ep_registered` |
| 4 | Wed Dec 9, 8 am | everyone registered | `ep_registered` |
| 5 | Dec 9, 11:45 am | everyone registered | `ep_registered` |
| 6 | Thu Dec 10, 8 am | everyone registered | `ep_registered` |
| 7 | Dec 10, 11:45 am | everyone registered | `ep_registered` |
| 8 | Fri Dec 11, 8 am | VIPs only | `ep_vip` |
| 9 | Dec 11, 11:45 am | VIPs only | `ep_vip` |

Check that VIPs also have `ep_registered`. If not, add `ep_vip` to emails 1 to 7. Keep each one plain, with the Zoom link first.
Do not send a reminder twice: if a Kit email already goes out at that time, add the link to it instead.

### 1. Mon Dec 7, 9 am
Subject: Your Zoom link for tomorrow
Preview: One link for all three days.

Hi {{ subscriber.first_name }},

Here's your Zoom link. It's the same one all three days:

https://exitplan.howwegrowtoday.com/live

Tuesday, Wednesday and Thursday, December 8, 9 and 10
12:00 to 1:30 pm New York

Two things to do now:
1. Save this email, or put the link in your calendar.
2. Open Zoom once today, so any update is done before we start.

See you tomorrow,
Ana

### 2. Tue Dec 8, 8 am
Subject: Day 1 is today
Preview: 12:00 pm New York. Your Zoom link is inside.

Hi {{ subscriber.first_name }},

Day 1 is today at 12:00 pm New York.

Join here: https://exitplan.howwegrowtoday.com/live

Today we find your first readers: who you want to reach, what you want to be known for, and where to start when nobody knows your name yet.

Come a few minutes early, and have something to write with.

Ana

### 3. Tue Dec 8, 11:45 am
Subject: We start in 15 minutes
Preview: The room is open.

Join here: https://exitplan.howwegrowtoday.com/live

See you in there,
Ana

### 4. Wed Dec 9, 8 am
Subject: Day 2 is today
Preview: 12:00 pm New York. Same Zoom link.

Hi {{ subscriber.first_name }},

Day 2 is today at 12:00 pm New York.

Join here: https://exitplan.howwegrowtoday.com/live

Today we choose a product worth building a business around. Bring your Exit Number and your Offer Flow ideas.

Missed Day 1? Come anyway.

Ana

### 5. Wed Dec 9, 11:45 am
Subject: Day 2 starts in 15 minutes
Preview: The room is open.

Join here: https://exitplan.howwegrowtoday.com/live

Ana

### 6. Thu Dec 10, 8 am
Subject: Day 3 is today
Preview: 12:00 pm New York. Same Zoom link.

Hi {{ subscriber.first_name }},

Our last day is today at 12:00 pm New York.

Join here: https://exitplan.howwegrowtoday.com/live

Today you write the ask: the email asking your readers to buy. Stay to the end. Five people there live win a 1:1 with me.

Ana

### 7. Thu Dec 10, 11:45 am
Subject: Day 3 starts in 15 minutes
Preview: The room is open.

Join here: https://exitplan.howwegrowtoday.com/live

Ana

### 8. Fri Dec 11, 8 am (VIPs only)
Subject: Your VIP Q&A is today
Preview: A new Zoom link, only for VIPs.

Hi {{ subscriber.first_name }},

Your VIP Q&A is today, 12:00 to 1:30 pm New York.

This is a new link, only for VIPs: https://exitplan.howwegrowtoday.com/vip-live

Bring your product idea, price, sales message or the decision you're stuck on. I'll review selected submissions and answer as many questions as fit.

Please don't share the link.

Ana

### 9. Fri Dec 11, 11:45 am (VIPs only)
Subject: Your VIP Q&A starts in 15 minutes
Preview: The room is open.

Join here: https://exitplan.howwegrowtoday.com/vip-live

Ana

### Welcome email: add this line for new sign-ups
Your Zoom link, the same for all three days: https://exitplan.howwegrowtoday.com/live

## WhatsApp posts
- Mon Dec 7 (both groups): Here's your Zoom link for all three days: https://exitplan.howwegrowtoday.com/live We start tomorrow at 12:00 pm New York.
- Dec 8, 9, 10, 11:45 am (both groups): We start in 15 minutes. Join here: https://exitplan.howwegrowtoday.com/live
- Dec 11, 11:45 am (VIP group only): Your VIP Q&A starts in 15 minutes. VIP link: https://exitplan.howwegrowtoday.com/vip-live
