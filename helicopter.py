from utils import randcell

class Helicopter(object):
    def __init__(self, w, h):
        rc = randcell(w, h)
        rx, ry = rc[0], rc[1]
        self.x = rx
        self.y = ry
        self.h = h
        self.w = w
        self.tank = 0
        self.mxtank = 1
        self.score = 0
        self.lifes = 20
    
    def move(self, dx, dy):
        nx, ny = dx + self.x, dy + self.y
        if (nx >= 0 and ny >= 0 and nx <=self.h-1 and ny <= self.w-1):
            self.x, self.y = nx, ny

    def print_stats(self):
        print("🪣  ", self.tank, "/", self.mxtank, sep="", end=" | ")
        print("🏆  ", self.score, end=" | ")
        print("❤️  ", self.lifes)

    def export_data(self):
        return {"score": self.score,
                "lifes": self.lifes,
                "x": self.x, "y": self.y,
                "tank": self.tank,
                "mxtank": self.mxtank}
    
    def import_data(self, data):
        self.x = data["x"] or 0
        self.y = data["y"] or 0
        self.tank = data["tank"] or 0
        self.mxtank = data["mxtank"] or 1
        self.lifes = data["lifes"] or 10
        self.score = data['score'] or 0