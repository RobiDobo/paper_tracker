import sqlite3

DB_NAME = "papers.db"

def clean_rejected_papers():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 1. Check how many rejected papers we have
    cursor.execute("SELECT COUNT(*) FROM processed_papers WHERE status = 'NO'")
    count = cursor.fetchone()[0]
    
    if count == 0:
        print("No rejected papers found to delete. Database is already clean.")
        conn.close()
        return
        
    print(f"Found {count} rejected (NO) papers in the database.")
    print("Deleting them so they can be re-evaluated with the new broader prompt...")
    
    # 2. Delete them
    cursor.execute("DELETE FROM processed_papers WHERE status = 'NO'")
    conn.commit()
    
    # 3. Verify what's left
    cursor.execute("SELECT COUNT(*) FROM processed_papers")
    remaining = cursor.fetchone()[0]
    
    print(f"\n✅ Successfully deleted {count} rejected papers.")
    print(f"🗄️ Database now contains {remaining} ACCEPTED (YES) papers.")
    print("You can now run the pipeline again, and it will re-check the rejected ones!")
    
    conn.close()

if __name__ == "__main__":
    clean_rejected_papers()