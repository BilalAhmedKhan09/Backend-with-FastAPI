import sqlite3
from .models import ShipmentStatus,ShipmentCreate,ShipmentUpdate,ShipmentRead
from typing import Any

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("Database.db",check_same_thread=False)
        self.cur = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cur.execute( """ CREATE TABLE IF NOT EXISTS Shipments(
                                id INTEGER PRIMARY KEY,
                                content VARCHAR,
                                weight REAL,
                                status TEXT)"""
                        )
        self.conn.commit()

    def new_shipment(self, shipment: ShipmentCreate) -> int:
        self.cur.execute("SELECT MAX(id) FROM Shipments")
        result = self.cur.fetchone()
        if result[0] is None:
            new_id = 1200 
        else:
            new_id = result[0] + 1
        self.cur.execute(""" INSERT INTO Shipments
                                VALUES(:id,:content,:weight,:status)
                        """,    {
                                    "id": new_id,
                                    **shipment.model_dump(),
                                    "status": "placed",
                                }
                        )
        self.conn.commit()
        return new_id
    
    def get_shipment(self,id:int) -> ShipmentRead:
        self.cur.execute("SELECT * FROM Shipments WHERE id = ?",(id,))
        row = self.cur.fetchone()
        if row is None:
            return None
        return {
            "id" : row[0],
            "content" : row[1],
            "weight" : row[2],
            "status" : row[3],
        } 

    def update_shipment(self,id:int,shipment:ShipmentUpdate) -> ShipmentRead:
        self.cur.execute("UPDATE Shipments SET status= :status WHERE id=:id",
                        {"id":id,
                         **shipment.model_dump()}
                        )
        self.conn.commit()
        return self.get_shipment(id)

    def delete_shipment(self,id:int) -> int:
        check = self.get_shipment(id)
        if check is None:
            return -1
        self.cur.execute("DELETE FROM Shipments WHERE id = ?",(id,))
        self.conn.commit()
        return 1

    def close(self):
        self.conn.close()