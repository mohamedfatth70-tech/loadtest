from locust import HttpUser, task, between

class CravesUser(HttpUser):
    wait_time = between(1, 4)

    @task(5)
    def forside(self):
        self.client.get("/")

    @task(2)
    def menu(self):
        self.client.get("/menu")

    @task(1)
    def kontakt(self):
        self.client.get("/kontakt")
