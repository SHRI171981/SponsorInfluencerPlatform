"""Adds a 'test' login (password 1234) for each role, with a little data so the dashboards are not empty.

Run once:  python seed_test_account.py     (safe to re-run)
  Admin       -> test / 1234
  Sponsor     -> test / 1234
  Influencer  -> test / 1234
"""
import os
import sqlite3

DB = os.path.join(os.path.dirname(__file__), 'db-directory', 'Models.db')


def run():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    if cur.execute("SELECT 1 FROM Sponsor WHERE Name = 'test'").fetchone():
        print('test accounts already exist')
        return

    if not cur.execute("SELECT 1 FROM Admin WHERE Name = 'test'").fetchone():
        cur.execute("INSERT INTO Admin (Name, Password, DOB, JoiningDate) VALUES ('test', '1234', '1995-01-01', '2026-12-01')")

    cur.execute(
        "INSERT INTO Sponsor (Name, Password, JoiningDate, Brand, Industry, Email, PhoneNo, BrandDescription, "
        "Address, Website, Flagged) VALUES ('test', '1234', '2026-12-01', 'Test Brand', 'Consumer Goods', "
        "'test@example.com', '123-456-0000', 'Everyday products for everyday people', '1 Demo Street', "
        "'www.testbrand.example', 0)")
    sponsor_id = cur.lastrowid

    cur.execute(
        "INSERT INTO Influencer (Name, Password, JoiningDate, Email, PhoneNo, Followers, Bio, Flagged) "
        "VALUES ('test', '1234', '2026-12-01', 'test.influencer@example.com', '123-456-0001', 25000, "
        "'Lifestyle and travel creator', 0)")
    influencer_id = cur.lastrowid

    def campaign(name, desc, start, end, inf, budget, goal, outreach, visibility):
        cur.execute(
            "INSERT INTO Campaign (Name, Description, StartDate, EndDate, SponsorID, InfluencerID, Budget, Goal, "
            "Outreach, Visibility, Flagged) VALUES (?,?,?,?,?,?,?,?,?,?,0)",
            (name, desc, start, end, sponsor_id, inf, budget, goal, outreach, visibility))
        return cur.lastrowid

    summer = campaign('Summer Launch', 'Introduce our new range to a wider audience.', '2026-10-01', '2027-03-31',
                      None, 12000, 'Brand Awareness', 2000, 'Public')
    festive = campaign('Festive Giveaway', 'Giveaway posts around the festive season.', '2026-11-01', '2027-01-31',
                       influencer_id, 8000, 'Engagement', 1500, 'Public')
    campaign('Back to School', 'Student-focused offers and reviews.', '2027-01-15', '2027-04-30',
             None, 6000, 'Sales', 1000, 'Private')

    def ad(title, desc, req, pay, campaign_id, status):
        cur.execute("INSERT INTO AdRequest (Title, Description, Requirements, Payment, CampaignID, Status) "
                    "VALUES (?,?,?,?,?,?)", (title, desc, req, pay, campaign_id, status))

    ad('Launch reel', 'A short reel showing the new range.', '1 reel, 30-45 seconds', 2000, summer, 'Pending')
    ad('Unboxing video', 'Unbox and react to the giveaway pack.', '1 video, tag the brand', 1500, festive, 'Accepted')
    ad('Instagram story series', 'Three stories over one week.', '3 stories with link sticker', 800, festive, 'Pending')
    ad('Product review', 'Honest review of one product.', '1 post with photos', 1200, festive, 'Closed')

    con.commit()
    con.close()
    print('test accounts added')


if __name__ == '__main__':
    run()
