# FeedForward — Manual Testing Guide

This document covers all manual test scenarios for the FeedForward platform.
Run `python manage.py seed_data` before testing to load demo data.

---

## Demo Credentials

| Role         | Username       | Password    | Notes                   |
|--------------|----------------|-------------|-------------------------|
| Admin        | admin_demo     | Admin@123   | Access `/admin/`        |
| Donor        | user_demo      | User@123    | Default demo account    |
| Donor        | ramesh_foods   | Demo@1234   | Extra donor             |
| Donor        | priya_kitchen  | Demo@1234   | Extra donor             |
| Donor        | suresh_caterers| Demo@1234   | Extra donor             |
| NGO          | hope_ngo       | Demo@1234   | Hope Foundation         |
| NGO          | feed_india     | Demo@1234   | Feed India Trust        |

---

## 1. Authentication Tests

### 1.1 Login — Happy Path

**Steps:**
1. Go to `http://127.0.0.1:8000/accounts/login/`
2. Enter `user_demo` / `User@123`
3. Click **Login**

**Expected:** Redirected to Donor Dashboard. Welcome message shown.

---

### 1.2 Login — Wrong Password

**Steps:**
1. Go to `/accounts/login/`
2. Enter `user_demo` / `wrongpassword`
3. Click **Login**

**Expected:** Stays on login page. Error message: *"Invalid username or password."*

---

### 1.3 Login — Empty Fields

**Steps:**
1. Go to `/accounts/login/`
2. Leave both fields blank
3. Click **Login**

**Expected:** Error: *"Both fields are required."* Page reloads, no crash.

---

### 1.4 Register — Donor Account

**Steps:**
1. Go to `/accounts/register/`
2. Fill in:
   - Username: `test_donor_01`
   - Email: `test@example.com`
   - Role: **Donor**
   - Phone: `9123456789`
   - Address: `10 Test Street, Chennai`
   - Password: `TestPass@123` (both fields)
3. Click **Create Account**

**Expected:** Redirected to Login page. Success message shown. Account exists in DB.

---

### 1.5 Register — NGO without Organization Name

**Steps:**
1. Go to `/accounts/register/`
2. Fill all fields, set Role to **NGO**, leave **Organization Name** blank
3. Click **Create Account**

**Expected:** Form error: *"Organization name is required for NGO accounts."* Account NOT created.

---

### 1.6 Register — Duplicate Username

**Steps:**
1. Try registering with username `user_demo` (already exists)

**Expected:** Form error: *"A user with that username already exists."*

---

### 1.7 Register — Password Too Short

**Steps:**
1. Enter password `abc` in both fields

**Expected:** Django validation error about minimum password length.

---

### 1.8 Logout

**Steps:**
1. Log in as any user
2. Click the username dropdown in the navbar
3. Click **Logout**

**Expected:** Redirected to login page. Session cleared. Navbar shows Login / Get Started.

---

## 2. Donor Flow Tests

> Log in as **user_demo / User@123** for these tests.

### 2.1 Donor Dashboard — Stats Display

**Steps:**
1. Log in as `user_demo`
2. View the dashboard at `/donor/`

**Expected:**
- 4 stat cards visible: Total, Available, Requested, Donated
- Recent Listings table shows up to 5 items
- Quick action links work (Add Food, My Listings, Requests)

---

### 2.2 Add Food — Valid Submission

**Steps:**
1. Go to `/add-food/`
2. Fill in:
   - Food Name: `Sambar Rice`
   - Notes: `Freshly cooked. No dairy.`
   - Quantity: `20`
   - Food Type: **Vegetarian**
   - Prepared At: (any past datetime)
   - Best Before: (a future datetime, at least 2 hrs ahead)
   - Pickup Address: `10 Test Street, Chennai`
3. Click **Submit Listing**

**Expected:** Redirected to My Listings. Success message. New listing shows with **Available** badge.

---

### 2.3 Add Food — Expiry Before Prepared Time

**Steps:**
1. Go to `/add-food/`
2. Set **Best Before** to a time *before* **Prepared At**
3. Submit

**Expected:** Form error: *"Expiry time must be after the prepared time."* No record created.

---

### 2.4 Add Food — Empty Required Fields

**Steps:**
1. Go to `/add-food/`
2. Leave **Food Name** blank
3. Submit

**Expected:** Form validation error. Page reloads, no record saved.

---

### 2.5 My Listings — View All

**Steps:**
1. Go to `/my-food/`

**Expected:**
- Lists all food posted by this donor
- Each row shows food name, quantity, type, date, status badge
- View (eye icon) and Delete (trash icon) buttons visible on available listings

---

### 2.6 Delete Food — Available Listing

**Steps:**
1. Go to `/my-food/`
2. Click the trash icon on an **Available** listing
3. Confirm the dialog

**Expected:** Listing removed. Success message. No longer appears in list.

---

### 2.7 Delete Food — Already Requested

**Steps:**
1. Find a listing with status **Requested** in `/my-food/`
2. Note that the delete button is NOT shown

**Expected:** No delete button visible. Only available listings can be removed.

---

### 2.8 View NGO Requests

**Steps:**
1. Go to `/view-requests/`

**Expected:**
- Shows all requests made by NGOs on this donor's food
- Pending requests show **Accept** and **Reject** buttons
- Accepted/rejected requests show status badge only

---

### 2.9 Accept a Request

**Steps:**
1. Go to `/view-requests/`
2. Find a **Pending** request
3. Click **Accept** and confirm

**Expected:**
- Request status changes to **Accepted**
- Food listing status changes to **Donated**
- Accept/Reject buttons disappear

---

### 2.10 Reject a Request

**Steps:**
1. Go to `/view-requests/`
2. Find a **Pending** request
3. Click **Reject** and confirm

**Expected:**
- Request status changes to **Rejected**
- Food listing goes back to **Available**

---

## 3. NGO Flow Tests

> Log in as **hope_ngo / Demo@1234** for these tests.

### 3.1 NGO Dashboard — Stats Display

**Steps:**
1. Log in as `hope_ngo`
2. View dashboard at `/ngo/`

**Expected:**
- 4 stat cards: Available Now, My Requests, Pending, Accepted
- Recent Requests section shows last 5 requests with status badges

---

### 3.2 Browse Available Food

**Steps:**
1. Go to `/available-food/`

**Expected:**
- Food cards displayed for all available listings
- Each card shows name, type badge, quantity, location, donor, expiry time
- Request form with optional pickup note visible

---

### 3.3 Search Food by Name

**Steps:**
1. Go to `/available-food/`
2. Type `Biryani` in the search box
3. Click **Filter**

**Expected:** Only listings with "Biryani" in name shown. Result count updates.

---

### 3.4 Filter by Food Type — Vegetarian

**Steps:**
1. Go to `/available-food/`
2. Select **Vegetarian** from the dropdown
3. Click **Filter**

**Expected:** Only vegetarian food shown. Non-veg cards hidden.

---

### 3.5 Filter by Food Type — Non-Vegetarian

**Steps:**
1. Select **Non-Vegetarian** from the dropdown
2. Click **Filter**

**Expected:** Only non-veg listings visible.

---

### 3.6 Search + Filter Combined

**Steps:**
1. Type `Curry` in search, select **Non-Vegetarian**, click Filter

**Expected:** Only non-veg listings with "Curry" in name shown.

---

### 3.7 Clear Filters

**Steps:**
1. Apply any filter
2. Click the **×** button next to the Filter button

**Expected:** All available food shows again. Search box cleared.

---

### 3.8 Request Food — With Pickup Note

**Steps:**
1. On `/available-food/`, find any listing
2. Enter `Will collect at 6 PM, have vehicle` in the note field
3. Click **Request This Food**

**Expected:**
- Success message: *"Request sent for..."*
- That food card disappears (status is now Requested)
- Request appears in My Requests page

---

### 3.9 Request Food — Without Note

**Steps:**
1. Leave the note field blank
2. Click **Request This Food**

**Expected:** Request created normally. Note field is optional.

---

### 3.10 Duplicate Request Prevention

**Steps:**
1. Request a food item
2. Try to request the same item again (if still available)

**Expected:** Message: *"You have already requested this item."* No duplicate created.

---

### 3.11 My Requests History

**Steps:**
1. Go to `/my-requests/`

**Expected:**
- Lists all requests made by this NGO
- Status badges show Pending / Accepted / Rejected
- Accepted requests show "Ready for pickup" note
- Pickup note is visible if provided

---

## 4. Food Detail Page Tests

### 4.1 View Food Detail — as Donor

**Steps:**
1. Log in as `user_demo`
2. Go to `/my-food/`, click the eye icon on a listing

**Expected:**
- Full food details shown (name, type, quantity, times, location)
- Donor info sidebar shown
- Remove Listing button visible if status is Available

---

### 4.2 View Food Detail — as NGO

**Steps:**
1. Log in as `hope_ngo`
2. Navigate to `/food/<id>/` for an available listing

**Expected:**
- Same detail view
- "Request this food" panel visible with note field and Request button

---

## 5. Profile Tests

### 5.1 View Profile

**Steps:**
1. Log in as any user
2. Click username in navbar → **My Profile**

**Expected:**
- Profile card shows username, role badge, email, phone, address
- Member since date shown
- Edit form on the right

---

### 5.2 Update Profile — Valid Data

**Steps:**
1. Go to `/accounts/profile/`
2. Update **First Name** to `Ravi`, **Phone** to `9000000999`
3. Click **Save Changes**

**Expected:** Success message. Profile card reflects updated values.

---

### 5.3 Update Profile — Invalid Phone Number

**Steps:**
1. Enter `abc` in the Phone field
2. Save

**Expected:** Validation error from the phone validator. Record NOT updated.

---

## 6. Admin Panel Tests

> Log in at `/admin/` with `admin_demo / Admin@123`

### 6.1 View Users

**Steps:**
1. Go to `/admin/accounts/user/`

**Expected:** All 7 demo users listed with role, phone, email, date joined. Filterable by role.

---

### 6.2 View Food Listings

**Steps:**
1. Go to `/admin/food/food/`

**Expected:** 8 listings with status, type, donor, expiry. Filterable by status and type.

---

### 6.3 View Requests

**Steps:**
1. Go to `/admin/requests/foodrequest/`

**Expected:** 3 requests shown with food name, NGO, status, timestamps.

---

### 6.4 Create User via Admin

**Steps:**
1. Go to `/admin/accounts/user/add/`
2. Fill all required fields including Role, Phone, Address
3. Save

**Expected:** New user created and listed.

---

## 7. Navigation & Responsiveness

### 7.1 Navbar Links — Donor

**Log in as donor, verify these links work:**
- Dashboard → `/donor/`
- Add Food → `/add-food/`
- My Listings → `/my-food/`
- Requests → `/view-requests/`
- Profile dropdown → `/accounts/profile/`
- Logout → `/accounts/login/`

---

### 7.2 Navbar Links — NGO

**Log in as NGO, verify:**
- Dashboard → `/ngo/`
- Browse Food → `/available-food/`
- My Requests → `/my-requests/`

---

### 7.3 Unauthenticated Access Guard

**Steps:**
1. Log out
2. Try visiting `/donor/` directly in the browser

**Expected:** Redirected to `/accounts/login/?next=/donor/`. After login, sent to original page.

---

### 7.4 Cross-Role Access Block

**Steps:**
1. Log in as NGO (`hope_ngo`)
2. Try visiting `/donor/` directly

**Expected:** Redirected to `/ngo/`. NGOs cannot see donor dashboard.

---

### 7.5 Mobile Responsiveness

**Steps:**
1. Open DevTools → Toggle device toolbar (Ctrl+Shift+M)
2. Set width to 375px (iPhone SE)
3. Test all pages

**Check:**
- [ ] Navbar collapses to hamburger menu
- [ ] Food cards stack vertically
- [ ] Stat cards in 2-column grid (not 4)
- [ ] Forms are full width
- [ ] Buttons are tappable size

---

## 8. Edge Cases

| Scenario | Input | Expected Result |
|---|---|---|
| Access non-existent food | `/food/999/` | 404 page |
| Access non-existent request | `/update-request/999/accept/` | 404 page |
| Donor tries to add food with quantity 0 | quantity = 0 | Form validation error |
| Very long food name | 101+ characters | Form validation error |
| SQL injection in search | `'; DROP TABLE food;` | Treated as plain text, no error |
| XSS in note field | `<script>alert(1)</script>` | Django auto-escapes, shown as text |

---

## 9. Sample Data Reference

### Food Listings Loaded by `seed_data`

| Food Name | Donor | Qty | Type | Status |
|---|---|---|---|---|
| Veg Biryani | user_demo | 25 | Veg | Available |
| Chapati & Dal Tadka | ramesh_foods | 30 | Veg | Available |
| Sandwich Platter | priya_kitchen | 40 | Veg | Available |
| Chicken Biryani | suresh_caterers | 15 | Non-Veg | Available |
| Paneer Butter Masala + Rice | ramesh_foods | 12 | Veg | Available |
| Mixed Vegetable Pulao | priya_kitchen | 50 | Veg | Requested |
| Idli & Sambar | suresh_caterers | 100 | Veg | Donated |
| Mutton Curry | user_demo | 8 | Non-Veg | Donated |

### Requests Loaded

| Food | NGO | Status | Note |
|---|---|---|---|
| Mixed Vegetable Pulao | hope_ngo | Pending | "Can pick up between 5 PM and 7 PM" |
| Idli & Sambar | hope_ngo | Accepted | "Will send 2 volunteers" |
| Mutton Curry | feed_india | Accepted | "Collecting at 8 PM" |

---

## Quick Smoke Test Checklist

Run through this in under 5 minutes to confirm everything works:

- [ ] Home page loads without login
- [ ] Register a new donor account
- [ ] Log in with new account → reaches dashboard
- [ ] Add a food listing → appears in My Listings
- [ ] Log in as `hope_ngo` → browse available food
- [ ] Request a food item → appears in My Requests as Pending
- [ ] Log back in as donor → request appears in View Requests
- [ ] Accept the request → status changes to Accepted / Donated
- [ ] Check admin panel at `/admin/` with `admin_demo`
