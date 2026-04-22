from vpython import *
import math
import time  # Добавлен импорт модуля time

# Настройка сцены
scene = canvas(title="Человечек идёт, садится и машет рукой (Севастьянова ИСТ-23-1Б)",
               width=800, height=600,
               center=vector(0, 0, 0),
               background=vector(0.5, 0.7, 1.0))  # Голубое небо

# Создание земли и дороги
ground = box(pos=vector(0, -2, 0),
             size=vector(20, 0.2, 10),
             color=vector(0.2, 0.6, 0.2))  # Трава

road = box(pos=vector(0, -1.5, 0),
           size=vector(18, 0.1, 3),
           color=vector(0.3, 0.3, 0.3))  # Асфальт

# Разметка на дороге
for i in range(-8, 9, 2):
    line = box(pos=vector(i, -1.45, 0),
               size=vector(0.2, 0.05, 0.5),
               color=vector(1, 1, 1))

# Скамейка
bench_seat = box(pos=vector(5, -1.2, 1.5),
                 size=vector(2, 0.1, 0.8),
                 color=vector(0.55, 0.27, 0.07))

bench_back = box(pos=vector(5, -0.8, 1.9),
                 size=vector(2, 0.5, 0.1),
                 color=vector(0.55, 0.27, 0.07))

bench_leg1 = box(pos=vector(4.2, -1.6, 1.5),
                 size=vector(0.1, 0.5, 0.1),
                 color=vector(0.4, 0.2, 0.05))

bench_leg2 = box(pos=vector(5.8, -1.6, 1.5),
                 size=vector(0.1, 0.5, 0.1),
                 color=vector(0.4, 0.2, 0.05))


# Создание человечка с помощью compound-объектов
class LittleMan:
    def __init__(self, start_x):
        self.x = start_x
        self.state = "walking"  # walking, sitting, waving
        self.walk_offset = 0
        self.wave_angle = 0
        self.wave_dir = 1
        self.sitting = False

        # Тело
        self.body = cylinder(pos=vector(start_x, -0.5, 0),
                             axis=vector(0, 0.8, 0),
                             radius=0.3,
                             color=vector(0.2, 0.4, 0.8))

        # Голова
        self.head = sphere(pos=vector(start_x, 0.4, 0),
                           radius=0.3,
                           color=vector(1, 0.85, 0.7))

        # Глаза
        self.eye_left = sphere(pos=vector(start_x - 0.12, 0.5, 0.28),
                               radius=0.07,
                               color=vector(0, 0, 0))
        self.eye_right = sphere(pos=vector(start_x + 0.12, 0.5, 0.28),
                                radius=0.07,
                                color=vector(0, 0, 0))

        # Нос
        self.nose = sphere(pos=vector(start_x, 0.4, 0.35),
                           radius=0.08,
                           color=vector(1, 0.7, 0.5))

        # Руки
        self.left_arm = cylinder(pos=vector(start_x - 0.3, 0.1, 0),
                                 axis=vector(-0.4, 0, 0),
                                 radius=0.08,
                                 color=vector(1, 0.85, 0.7))
        self.right_arm = cylinder(pos=vector(start_x + 0.3, 0.1, 0),
                                  axis=vector(0.4, 0, 0),
                                  radius=0.08,
                                  color=vector(1, 0.85, 0.7))

        # Ноги
        self.left_leg = cylinder(pos=vector(start_x - 0.15, -0.8, 0),
                                 axis=vector(-0.2, -0.6, 0),
                                 radius=0.1,
                                 color=vector(0.2, 0.4, 0.8))
        self.right_leg = cylinder(pos=vector(start_x + 0.15, -0.8, 0),
                                  axis=vector(0.2, -0.6, 0),
                                  radius=0.1,
                                  color=vector(0.2, 0.4, 0.8))

    def update(self, dt):
        if self.state == "walking":
            # Движение к скамейке
            if self.x < 4.5:
                self.x += 1.5 * dt
                self.walk_offset += 5 * dt

                # Анимация ходьбы
                leg_swing = math.sin(self.walk_offset) * 0.3
                arm_swing = math.sin(self.walk_offset) * 0.4

                self.left_leg.axis = vector(-0.2 + leg_swing, -0.6, 0)
                self.right_leg.axis = vector(0.2 - leg_swing, -0.6, 0)
                self.left_arm.axis = vector(-0.4 + arm_swing, 0, 0)
                self.right_arm.axis = vector(0.4 - arm_swing, 0, 0)
            else:
                self.state = "sitting"

        elif self.state == "sitting":
            # Садимся
            if not self.sitting:
                # Опускаем тело
                self.body.pos.y -= 0.05
                self.head.pos.y -= 0.05
                self.eye_left.pos.y -= 0.05
                self.eye_right.pos.y -= 0.05
                self.nose.pos.y -= 0.05
                self.left_arm.pos.y -= 0.05
                self.right_arm.pos.y -= 0.05
                self.left_leg.pos.y -= 0.05
                self.right_leg.pos.y -= 0.05

                # Меняем положение ног (сидячее положение)
                if self.body.pos.y <= -0.9:
                    self.sitting = True
                    self.state = "waving"
                    # Фиксируем ноги в сидячем положении
                    self.left_leg.axis = vector(-0.3, -0.3, 0)
                    self.right_leg.axis = vector(0.3, -0.3, 0)

        elif self.state == "waving":
            # Машем правой рукой
            self.wave_angle += 8 * dt * self.wave_dir
            if self.wave_angle > 0.8:
                self.wave_dir = -1
            elif self.wave_angle < -0.2:
                self.wave_dir = 1

            # Анимация махания
            wave_y = math.sin(self.wave_angle * 8) * 0.3
            self.right_arm.axis = vector(0.6, wave_y, 0)

            # Левая рука на колене
            self.left_arm.axis = vector(-0.3, -0.2, 0)

    def draw(self):
        # Обновляем позиции всех частей тела
        self.body.pos.x = self.x
        self.head.pos.x = self.x
        self.eye_left.pos.x = self.x - 0.12
        self.eye_right.pos.x = self.x + 0.12
        self.nose.pos.x = self.x
        self.left_arm.pos.x = self.x - 0.3
        self.right_arm.pos.x = self.x + 0.3
        self.left_leg.pos.x = self.x - 0.15
        self.right_leg.pos.x = self.x + 0.15

        # Анимация глаз (моргание)
        if self.state == "waving" and math.sin(time.time() * 3) > 0.95:
            self.eye_left.radius = 0.02
            self.eye_right.radius = 0.02
        else:
            self.eye_left.radius = 0.07
            self.eye_right.radius = 0.07


# Создаём деревья
def create_tree(x, z):
    trunk = cylinder(pos=vector(x, -1.5, z),
                     axis=vector(0, 1.2, 0),
                     radius=0.2,
                     color=vector(0.55, 0.27, 0.07))
    foliage1 = cone(pos=vector(x, -0.3, z),
                    axis=vector(0, 0.6, 0),
                    radius=0.4,
                    color=vector(0.2, 0.7, 0.2))
    foliage2 = cone(pos=vector(x, 0.1, z),
                    axis=vector(0, 0.5, 0),
                    radius=0.3,
                    color=vector(0.1, 0.6, 0.1))
    return trunk, foliage1, foliage2


# Создаём деревья
tree1 = create_tree(-7, -2)
tree2 = create_tree(-7, 2)
tree3 = create_tree(7, -2)
tree4 = create_tree(7, 2)

# Солнце
sun = sphere(pos=vector(-8, 4, -5),
             radius=0.8,
             color=vector(1, 1, 0),
             emissive=True)

# Облака
cloud1 = compound([
    sphere(pos=vector(-3, 2.5, -3), radius=0.4, color=vector(1, 1, 1)),
    sphere(pos=vector(-2.5, 2.3, -3), radius=0.3, color=vector(1, 1, 1)),
    sphere(pos=vector(-3.5, 2.3, -3), radius=0.3, color=vector(1, 1, 1))
])

cloud2 = compound([
    sphere(pos=vector(4, 3, -2.5), radius=0.5, color=vector(1, 1, 1)),
    sphere(pos=vector(4.5, 2.8, -2.5), radius=0.4, color=vector(1, 1, 1)),
    sphere(pos=vector(3.5, 2.8, -2.5), radius=0.4, color=vector(1, 1, 1))
])

# Создаём человечка
man = LittleMan(-6)

# Текст приветствия
hello_text = None

# Основной цикл анимации
last_time = time.time()

while True:
    dt = time.time() - last_time
    last_time = time.time()

    # Ограничиваем dt для стабильности
    if dt > 0.1:
        dt = 0.1

    # Обновляем состояние человечка
    man.update(dt)
    man.draw()

    # Показываем текст "Привет!" когда машет
    if man.state == "waving":
        if hello_text is None:
            hello_text = label(pos=vector(man.x + 1, man.body.pos.y + 1.5, 0),
                               text="Привет! 👋",
                               height=20,
                               color=vector(1, 0, 0),
                               box=False)
        else:
            hello_text.pos = vector(man.x + 1, man.body.pos.y + 1.5, 0)
    elif hello_text is not None:
        hello_text.visible = False
        hello_text = None

    # Анимация облаков
    cloud1.pos.x += 0.1 * dt
    cloud2.pos.x += 0.05 * dt
    if cloud1.pos.x > 10:
        cloud1.pos.x = -10
    if cloud2.pos.x > 10:
        cloud2.pos.x = -10

    # Небольшая задержка для плавности
    rate(60)