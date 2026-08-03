from database import Database


class ServiceModel:

    def __init__(self):
        self.db = Database()

    def add_service(self, service_name, sac_code, gst_percent, rate):

        cur = self.db.conn.cursor()

        cur.execute("""
        INSERT INTO services
        (
            service_name,
            sac_code,
            gst_percent,
            rate
        )
        VALUES (?,?,?,?)
        """,
        (
            service_name,
            sac_code,
            gst_percent,
            rate
        ))

        self.db.conn.commit()

    def get_services(self):

        cur = self.db.conn.cursor()

        cur.execute("""
        SELECT *
        FROM services
        ORDER BY service_name
        """)

        return cur.fetchall()

    def update_service(
        self,
        service_id,
        service_name,
        sac_code,
        gst_percent,
        rate
    ):

        cur = self.db.conn.cursor()

        cur.execute("""
        UPDATE services
        SET
            service_name=?,
            sac_code=?,
            gst_percent=?,
            rate=?
        WHERE id=?
        """,
        (
            service_name,
            sac_code,
            gst_percent,
            rate,
            service_id
        ))

        self.db.conn.commit()

    def delete_service(self, service_id):

        cur = self.db.conn.cursor()

        cur.execute(
            "DELETE FROM services WHERE id=?",
            (service_id,)
        )

        self.db.conn.commit()