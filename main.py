from database import init_db, save_book
from scraper import fetch_books
from notifier import send_telegram_msg

def main():
    print("[+] Starting bot...")
    init_db()

    print("[+] Fetching books...")
    books = fetch_books()
    print(f"[+] Fetched {len(books)} books.")

    new_books_count = 0
    for book in books:
        if save_book(book["title"], book["price"], book["rating"]):
            new_books_count += 1
            msg = (
                f"📚 *New Book Found!*\n\n"
                f"*Title:* {book['title']}\n"
                f"*Price:* {book['price']}\n"
                f"*Rating:* {book['rating']}"
            )
            print(f"[+] Sending notification for: {book['title']}")
            send_telegram_msg(msg)

    if new_books_count == 0:
        print("[i] No new books found. Database is up to date.")
    else:
        print(f"[i] Completed! {new_books_count} new book notification(s) sent successfully.")

if __name__ == "__main__":
    main()    