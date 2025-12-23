import sqlite3
from datetime import date

class TaskManager:
    def __init__(self):
        #new instance everytime
        self.conn=sqlite3.connect("toDoApp.db")
        self.cursor=self.conn.cursor()
        self.cursor.execute('''
                       CREATE TABLE IF NOT EXISTS TASKS(
                       TASK_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                       TASK_NAME TEXT NOT NULL,
                       DATE TEXT NOT NULL,
                       PRIORITY INTEGER NOT NULL DEFAULT 2 CHECK (PRIORITY BETWEEN 1 AND 3),
                       COMPLETED INTEGER NOT NULL DEFAULT 0 CHECK (COMPLETED IN (0,1))
                       )
                       ''')
        self.conn.commit()
        #DATE IN YYYY-MM-DD FORMAT

    def add_task(self, task, priority=2):
        today=date.today().isoformat()
        self.cursor.execute("INSERT INTO TASKS(DATE, TASK_NAME, PRIORITY, COMPLETED) VALUES (?, ?, ?, ?)", (today, task, priority, 0))
        self.conn.commit()

    def get_tasks_for_day(self, task_date):
        self.cursor.execute("SELECT * FROM TASKS WHERE DATE=?",(task_date, ))
        return self.cursor.fetchall()
    
    def delete_tasks_for_day(self, task_date):
        self.cursor.execute("DELETE FROM TASKS WHERE DATE=?",(task_date, ))
        self.conn.commit()

    def delete_task(self, task_id):
        self.cursor.execute("DELETE FROM TASKS WHERE TASK_ID=?",(task_id, ))
        self.conn.commit()

    def update_task(self, task_id, task_name=None, priority=None):
        if task_name is not None:#inside the function -> (task_name="Study", date=None, priority=None, completed=None) here None means no change to be done
            self.cursor.execute("UPDATE TASKS SET TASK_NAME=? WHERE TASK_ID=?",(task_name, task_id))

        if priority is not None:#inside the function -> (task_name=None, date=None, priority=3, completed=None) here None means no change to be done
            self.cursor.execute("UPDATE TASKS SET PRIORITY=? WHERE TASK_ID=?",(priority, task_id))

        self.conn.commit()
       
    def toggle_task_status(self, task_id):
        self.cursor.execute("UPDATE TASKS SET COMPLETED= NOT COMPLETED WHERE TASK_ID=?",(task_id, ))
        self.conn.commit()

    def close(self):
        self.conn.close()

def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    print("\nTASK_ID | STATUS | TASK_NAME | PRIORITY | DATE")
    print("-----------------------------------------")
    for t in tasks:
        status="✓" if t[4]==1 else " "
        print(f"{t[0]:<2} | [{status}] | {t[1]:<20} | {t[3]} | {t[2]}")#< means left aligned, 2 means width of 2 characters
    
def main():
    tm=TaskManager()

    while True:
        print("\n ---------- To Do List ----------")
        print("1. Add Task")
        print("2. View Tasks for a day")
        print("3. Toggle Task Status")
        print("4. Update task")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Choose an option number: ").strip()

        if choice == "1":
            taskname= input("Task name: ").strip()
            if not taskname:
                print("Task name cannot be empty. ")
                continue

            priority= input("Priority (1-High, default=2-Med, 3-Low): ").strip()
            priority=int(priority) if priority else 2
            tm.add_task(taskname, priority)
            print("Task added.")
            
        elif choice == "2":
            day=input("Enter date (YYYY-MM-DD) default=today: ").strip()
            if not day:
                day=date.today().isoformat()
            tasks= tm.get_tasks_for_day(day)
            print_tasks(tasks)
        elif choice =="3":
            task_id=int(input("Task ID to toggle: "))
            tm.toggle_task_status(task_id)
            print("Task status updated.")
        elif choice =="4":
            task_id=int(input("Task ID to update: "))
            name=input("New task name (leave blank to keep): ").strip()
            pr = input("New priority (1–3, blank to keep): ").strip()

            tm.update_task(
                task_id,
                task_name=name if name else None,
                priority=int(pr) if pr else None
            )
            print("Task updated.")
        
        elif choice=="5":
            task_id=int(input("Task ID to delete: "))
            tm.delete_task(task_id)
            print("Task deleted.")

        elif choice=="6":
            tm.close()
            print("Goodbye")
            break

        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()