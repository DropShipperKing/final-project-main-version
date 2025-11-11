@namespace
class SpriteKind:
    EnemyProjectile = SpriteKind.create()
    BouncePad = SpriteKind.create()
    LavaEffect = SpriteKind.create()
    EnemyBoss = SpriteKind.create()
    EnemyBossProjectile = SpriteKind.create()
@namespace
class StatusBarKind:
    EnemyBossHealth = StatusBarKind.create()

def on_on_overlap(sprite, otherSprite):
    global invincible
    if invincible == 0:
        invincible = 1
        HeroStatusBar.value += -20
        for index in range(4):
            Hero.set_flag(SpriteFlag.INVISIBLE, True)
            pause(100)
            Hero.set_flag(SpriteFlag.INVISIBLE, False)
            pause(100)
        invincible = 0
sprites.on_overlap(SpriteKind.player, SpriteKind.EnemyBoss, on_on_overlap)

def SpawnEnemyBosses():
    global EnemyBosses, statusbarenemybosses
    sprites.destroy_all_sprites_of_kind(SpriteKind.EnemyBoss)
    for value in tiles.get_tiles_by_type(assets.tile("""
        myTile9
        """)):
        EnemyBosses = sprites.create(img("""
                . . . . f f f f f f . . . . . .
                . . . f 6 7 7 7 7 6 f . . . . .
                . . f 7 7 7 7 7 7 7 7 f . . . .
                . f 6 7 7 7 7 7 7 7 7 6 f . . .
                . f 7 f 6 6 6 6 f 7 7 7 f . . .
                . f 7 6 f 6 6 f 6 7 7 7 f . . .
                . f 7 7 7 7 7 7 7 7 7 7 f . . .
                . . f 7 7 7 7 6 f 7 7 6 f f . .
                . . . f f f f f 7 7 6 f 2 2 f .
                . . f 7 2 7 7 7 6 f f 2 2 2 2 f
                . f 7 7 2 7 7 f f f 4 2 2 2 f f
                f 5 5 5 5 7 4 f f f 4 4 4 f . .
                f 5 5 5 5 5 4 4 f 4 4 4 4 f . .
                f 5 5 5 5 5 5 4 4 4 4 4 f f . .
                . f 5 5 5 5 5 5 5 4 4 4 f . . .
                . . f f f f f f f f f f . . . .
                """),
            SpriteKind.EnemyBoss)
        tiles.place_on_tile(EnemyBosses, value)
        tiles.set_tile_at(value, assets.tile("""
            transparency16
            """))
        statusbarenemybosses = statusbars.create(20, 4, StatusBarKind.EnemyBossHealth)
        statusbarenemybosses.set_color(7, 2, 7)
        statusbarenemybosses.set_bar_border(1, 15)
        statusbarenemybosses.set_bar_size(20, 4)
        statusbarenemybosses.position_direction(CollisionDirection.TOP)
        statusbarenemybosses.attach_to_sprite(EnemyBosses)

def on_overlap_tile(sprite2, location):
    info.change_score_by(3)
    tiles.set_tile_at(location, assets.tile("""
        myTile2
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile1
        """),
    on_overlap_tile)

def on_up_pressed():
    if Hero.is_hitting_tile(CollisionDirection.BOTTOM) and HeroWaterPowerUp == 1:
        Hero.vy = -200
    elif Hero.is_hitting_tile(CollisionDirection.BOTTOM):
        Hero.vy = -160
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

def on_on_overlap2(sprite3, otherSprite2):
    global invincible
    if invincible == 0:
        invincible = 1
        HeroStatusBar.value += -12.5
        sprites.destroy(sprite3)
        for index2 in range(4):
            Hero.set_flag(SpriteFlag.INVISIBLE, True)
            pause(100)
            Hero.set_flag(SpriteFlag.INVISIBLE, False)
            pause(100)
        invincible = 0
sprites.on_overlap(SpriteKind.EnemyProjectile,
    SpriteKind.player,
    on_on_overlap2)

def on_b_pressed():
    global BulletCooldownRight, HeroPowerUpBulletRightFire, HeroPowerUpBulletRightWater, BulletRight
    if HeroFirePowerUp == 1 and BulletCooldownRight == 0:
        BulletCooldownRight += 1
        HeroPowerUpBulletRightFire = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . 2 2 . .
                . . . . . . . . . . . 2 2 2 . .
                . . . . . . . . 2 2 2 2 4 2 . .
                . . . . . . . 2 2 4 4 4 5 2 . .
                . . . . . 2 2 2 4 4 5 5 5 2 . .
                . . . . 2 4 4 4 5 5 5 5 5 2 . .
                . . . . 2 4 4 4 5 5 5 5 5 2 . .
                . . . . . 2 2 2 4 4 5 5 5 2 . .
                . . . . . . . 2 2 4 4 4 5 2 . .
                . . . . . . . . 2 2 2 2 4 2 . .
                . . . . . . . . . . . 2 2 2 . .
                . . . . . . . . . . . . 2 2 . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            Hero,
            76,
            0)
        HeroPowerUpBulletRightFire.start_effect(effects.fire)
        pause(300)
        BulletCooldownRight = 0
    elif HeroWaterPowerUp == 1 and BulletCooldownRight == 0:
        BulletCooldownRight += 1
        HeroPowerUpBulletRightWater = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . 8 8 . .
                . . . . . . . . . . . 8 8 8 . .
                . . . . . . . . 8 8 8 8 6 8 . .
                . . . . . . . 8 8 6 6 6 9 8 . .
                . . . . . 8 8 8 6 6 9 9 9 8 . .
                . . . . 8 6 6 6 9 9 9 9 9 8 . .
                . . . . 8 6 6 6 9 9 9 9 9 8 . .
                . . . . . 8 8 8 6 6 9 9 9 8 . .
                . . . . . . . 8 8 6 6 6 9 8 . .
                . . . . . . . . 8 8 8 8 6 8 . .
                . . . . . . . . . . . 8 8 8 . .
                . . . . . . . . . . . . 8 8 . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            Hero,
            76,
            0)
        HeroPowerUpBulletRightWater.start_effect(effects.fountain)
        pause(300)
        BulletCooldownRight = 0
    elif BulletCooldownLeft == 0:
        BulletCooldownRight += 1
        BulletRight = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . f f f f . . . . . . .
                . . . . . f f f f f . . . . . .
                . . . . . f f f f . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            Hero,
            50,
            0)
        pause(300)
        BulletCooldownRight = 0
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_a_pressed():
    global BulletCooldownLeft, HeroPowerUpBulletLeftFire, HeroPowerUpBulletLeftWater, BulletLeft
    if HeroFirePowerUp == 1 and BulletCooldownLeft == 0:
        BulletCooldownLeft += 1
        HeroPowerUpBulletLeftFire = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . . . . . . .
                . . 2 2 . . . . . . . . . . . .
                . . 2 2 2 . . . . . . . . . . .
                . . 2 4 2 2 2 2 . . . . . . . .
                . . 2 5 4 4 4 2 2 . . . . . . .
                . . 2 5 5 5 4 4 2 2 2 . . . . .
                . . 2 5 5 5 5 5 4 4 4 2 . . . .
                . . 2 5 5 5 5 5 4 4 4 2 . . . .
                . . 2 5 5 5 4 4 2 2 2 . . . . .
                . . 2 5 4 4 4 2 2 . . . . . . .
                . . 2 4 2 2 2 2 . . . . . . . .
                . . 2 2 2 . . . . . . . . . . .
                . . 2 2 . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            Hero,
            -76,
            0)
        HeroPowerUpBulletLeftFire.start_effect(effects.fire)
        pause(300)
        BulletCooldownLeft = 0
    elif HeroWaterPowerUp == 1 and BulletCooldownLeft == 0:
        BulletCooldownLeft += 1
        HeroPowerUpBulletLeftWater = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . . . . . . .
                . . 8 8 . . . . . . . . . . . .
                . . 8 8 8 . . . . . . . . . . .
                . . 8 6 8 8 8 8 . . . . . . . .
                . . 8 9 6 6 6 8 8 . . . . . . .
                . . 8 9 9 9 6 6 8 8 8 . . . . .
                . . 8 9 9 9 9 9 6 6 6 8 . . . .
                . . 8 9 9 9 9 9 6 6 6 8 . . . .
                . . 8 9 9 9 6 6 8 8 8 . . . . .
                . . 8 9 6 6 6 8 8 . . . . . . .
                . . 8 6 8 8 8 8 . . . . . . . .
                . . 8 8 8 . . . . . . . . . . .
                . . 8 8 . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            Hero,
            -76,
            0)
        HeroPowerUpBulletLeftWater.start_effect(effects.fountain)
        pause(300)
        BulletCooldownLeft = 0
    elif BulletCooldownRight == 0:
        BulletCooldownLeft += 1
        BulletLeft = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . f f f f . . . . .
                . . . . . . f f f f f . . . . .
                . . . . . . . f f f f . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            Hero,
            -50,
            0)
        pause(300)
        BulletCooldownLeft = 0
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_on_zero(status):
    sprites.destroy(status.sprite_attached_to())
statusbars.on_zero(StatusBarKind.EnemyBossHealth, on_on_zero)

def FireEffectOverLava():
    global FireEffect
    sprites.destroy_all_sprites_of_kind(SpriteKind.LavaEffect)
    for value2 in tiles.get_tiles_by_type(assets.tile("""
        myTile8
        """)):
        FireEffect = sprites.create(img("""
                . . . . . . . . . . . 6 6 6 6 6
                . . . . . . . . . 6 6 7 7 7 7 8
                . . . . . . 8 8 8 7 7 8 8 6 8 8
                . . e e e e c 6 6 8 8 . 8 7 8 .
                . e 2 5 4 2 e c 8 . . . 6 7 8 .
                e 2 4 2 2 2 2 2 c . . . 6 7 8 .
                e 2 2 2 2 2 2 2 c . . . 8 6 8 .
                e 2 e e 2 2 2 2 e e e e c 6 8 .
                c 2 e e 2 2 2 2 e 2 5 4 2 c 8 .
                . c 2 e e e 2 e 2 4 2 2 2 2 c .
                . . c 2 2 2 e e 2 2 2 2 2 2 2 e
                . . . e c c e c 2 2 2 2 2 2 2 e
                . . . . . . . c 2 e e 2 2 e 2 c
                . . . . . . . c e e e e e e 2 c
                . . . . . . . . c e 2 2 2 2 c .
                . . . . . . . . . c c c c c . .
                """),
            SpriteKind.LavaEffect)
        tiles.place_on_tile(FireEffect, value2)
        tiles.set_tile_at(value2, assets.tile("""
            transparency16
            """))
        FireEffect.start_effect(effects.fire)
        FireEffect.set_flag(SpriteFlag.INVISIBLE, True)

def on_overlap_tile2(sprite4, location2):
    global HeroFirePowerUp
    if HeroWaterPowerUp == 0:
        info.change_score_by(3)
        HeroFirePowerUp = 1
        tiles.set_tile_at(location2, assets.tile("""
            myTile4
            """))
        Hero.set_image(img("""
            . . . . . . 2 2 2 2 . . . . . .
            . . . . 2 2 2 4 4 2 2 2 . . . .
            . . . 2 2 2 4 5 5 4 2 2 2 . . .
            . . 2 2 2 4 5 5 5 5 4 2 2 2 . .
            . . 2 2 4 5 5 5 5 5 5 4 2 2 . .
            . . 2 4 5 2 2 2 2 2 2 5 4 2 . .
            . . 2 2 2 2 e e e e 2 2 2 2 . .
            . 2 2 f 2 b f 4 4 f b 2 f 2 2 .
            . 2 f f 4 1 f d d f 1 4 f f 2 .
            . . f f f d d d d d d f f f . .
            . . . f f f 4 4 4 4 f f f . . .
            . . 2 4 f 4 4 4 4 4 4 f 4 2 . .
            . . 4 5 f 4 4 4 4 4 4 f 5 4 . .
            . . 4 4 f 2 2 5 5 2 2 f 4 4 . .
            . . . . . f f f f f f . . . . .
            . . . . . f f . . f f . . . . .
            """))
    else:
        info.change_score_by(3)
        tiles.set_tile_at(location2, assets.tile("""
            myTile4
            """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile3
        """),
    on_overlap_tile2)

def on_on_overlap3(sprite5, otherSprite3):
    info.change_score_by(1)
    statusbars.get_status_bar_attached_to(StatusBarKind.enemy_health, sprite5).value += -50
    sprites.destroy(otherSprite3)
sprites.on_overlap(SpriteKind.enemy, SpriteKind.projectile, on_on_overlap3)

def on_on_overlap4(sprite6, otherSprite4):
    info.change_score_by(5)
    statusbars.get_status_bar_attached_to(StatusBarKind.EnemyBossHealth, otherSprite4).value += -20
    sprites.destroy(sprite6)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.EnemyBoss, on_on_overlap4)

def on_on_zero2(status2):
    sprites.destroy(status2.sprite_attached_to())
statusbars.on_zero(StatusBarKind.enemy_health, on_on_zero2)

def on_overlap_tile3(sprite7, location3):
    info.change_score_by(1)
    tiles.set_tile_at(location3, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.chest_closed,
    on_overlap_tile3)

def on_on_zero3(status3):
    game.game_over(False)
statusbars.on_zero(StatusBarKind.health, on_on_zero3)

def on_overlap_tile4(sprite8, location4):
    global HeroWaterPowerUp
    if HeroFirePowerUp == 0:
        info.change_score_by(3)
        HeroWaterPowerUp = 1
        tiles.set_tile_at(location4, assets.tile("""
            myTile6
            """))
        Hero.set_image(img("""
            . . . . . . 8 8 8 8 . . . . . .
            . . . . 8 8 8 6 6 8 8 8 . . . .
            . . . 8 8 8 6 9 9 6 8 8 8 . . .
            . . 8 8 8 6 9 9 9 9 6 8 8 8 . .
            . . 8 8 6 9 9 9 9 9 9 6 8 8 . .
            . . 8 6 9 8 8 8 8 8 8 9 6 8 . .
            . . 8 8 8 8 9 9 9 9 8 8 8 8 . .
            . 8 8 f 8 b f 6 6 f b 8 f 8 8 .
            . 8 f f 6 1 f 8 8 f 1 6 f f 8 .
            . . f f f 8 8 8 8 8 8 f f f . .
            . . . f f f 6 6 6 6 f f f . . .
            . . 8 6 f 6 6 6 6 6 6 f 6 8 . .
            . . 6 9 f 6 6 6 6 6 6 f 9 6 . .
            . . 6 6 f 8 8 9 9 8 8 f 6 6 . .
            . . . . . f f f f f f . . . . .
            . . . . . f f . . f f . . . . .
            """))
    else:
        info.change_score_by(3)
        tiles.set_tile_at(location4, assets.tile("""
            myTile6
            """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile5
        """),
    on_overlap_tile4)

def on_overlap_tile5(sprite9, location5):
    global Levels, Mushroom
    Levels += 1
    if Levels == 2:
        tiles.set_current_tilemap(tilemap("""
            level8
            """))
        spawnNewEnemies()
        FireEffectOverLava()
        sprites.destroy_all_sprites_of_kind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img("""
                ................................
                ................................
                ..........bbbbbbbbbbbb..........
                .......bbb331111333333bbb.......
                .....cbb3331111113333333bbb.....
                ....cb33333311113333333111db....
                ...cb3111133333333333311111db...
                ..cbb1111113333333333311111ddc..
                .cbbd1111113333333333331111ddbc.
                cbbbdd11111333333111333311ddbbbc
                cbbbdddd1133333311111333bbbbbbbc
                ccbbbddddbbb33331111dbbbbbbbbbcc
                .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
                ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
                .....cccccccccccccccccccccc.....
                ..........bbbdddd11dbb..........
                """),
            SpriteKind.BouncePad)
        tiles.place_on_tile(Hero, tiles.get_tile_location(0, 6))
        tiles.place_on_tile(Mushroom, tiles.get_tile_location(18, 18))
        HeroStatusBar.value = 100
        game.splash("Level Two", "Well Done")
        game.splash("On this level you can receive a power up from one of the hidden chests")
        game.splash("But if you choose one you can not choose the other")
    elif Levels == 3:
        tiles.set_current_tilemap(tilemap("""
            level7
            """))
        spawnNewEnemies()
        FireEffectOverLava()
        SpawnEnemyBosses()
        tiles.place_on_tile(Hero, tiles.get_tile_location(0, 7))
        sprites.destroy_all_sprites_of_kind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img("""
                ................................
                ................................
                ..........bbbbbbbbbbbb..........
                .......bbb331111333333bbb.......
                .....cbb3331111113333333bbb.....
                ....cb33333311113333333111db....
                ...cb3111133333333333311111db...
                ..cbb1111113333333333311111ddc..
                .cbbd1111113333333333331111ddbc.
                cbbbdd11111333333111333311ddbbbc
                cbbbdddd1133333311111333bbbbbbbc
                ccbbbddddbbb33331111dbbbbbbbbbcc
                .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
                ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
                .....cccccccccccccccccccccc.....
                ..........bbbdddd11dbb..........
                """),
            SpriteKind.BouncePad)
        HeroStatusBar.value = 100
        tiles.place_on_tile(Mushroom, tiles.get_tile_location(2, 18))
        game.splash("Level Three", "Well Done")
    else:
        game.game_over(True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile10
        """),
    on_overlap_tile5)

def on_on_overlap5(sprite10, otherSprite5):
    HeroStatusBar.value += -50
    sprites.destroy(otherSprite5)
sprites.on_overlap(SpriteKind.player,
    SpriteKind.EnemyBossProjectile,
    on_on_overlap5)

def spawnNewEnemies():
    global enemyBasic, statusbarenemybasic
    sprites.destroy_all_sprites_of_kind(SpriteKind.enemy)
    sprites.destroy_all_sprites_of_kind(SpriteKind.projectile)
    for value3 in tiles.get_tiles_by_type(assets.tile("""
        myTile
        """)):
        enemyBasic = sprites.create(img("""
                . . . . c c c c c c . . . . . .
                . . . c 6 7 7 7 7 6 c . . . . .
                . . c 7 7 7 7 7 7 7 7 c . . . .
                . c 6 7 7 7 7 7 7 7 7 6 c . . .
                . c 7 c 6 6 6 6 c 7 7 7 c . . .
                . f 7 6 f 6 6 f 6 7 7 7 f . . .
                . f 7 7 7 7 7 7 7 7 7 7 f . . .
                . . f 7 7 7 7 6 c 7 7 6 f c . .
                . . . f c c c c 7 7 6 f 7 7 c .
                . . c 7 2 7 7 7 6 c f 7 7 7 7 c
                . c 7 7 2 7 7 c f c 6 7 7 6 c c
                c 1 1 1 1 7 6 f c c 6 6 6 c . .
                f 1 1 1 1 1 6 6 c 6 6 6 6 f . .
                f 6 1 1 1 1 1 6 6 6 6 6 c f . .
                . f 6 1 1 1 1 1 1 6 6 6 f . . .
                . . c c c c c c c c c f . . . .
                """),
            SpriteKind.enemy)
        tiles.place_on_tile(enemyBasic, value3)
        tiles.set_tile_at(value3, assets.tile("""
            transparency16
            """))
        statusbarenemybasic = statusbars.create(20, 4, StatusBarKind.enemy_health)
        statusbarenemybasic.set_color(7, 2, 7)
        statusbarenemybasic.set_status_bar_flag(StatusBarFlag.SMOOTH_TRANSITION, True)
        statusbarenemybasic.set_bar_size(20, 4)
        statusbarenemybasic.position_direction(CollisionDirection.TOP)
        statusbarenemybasic.attach_to_sprite(enemyBasic)
        statusbarenemybasic.set_bar_border(1, 15)

def on_overlap_tile6(sprite11, location6):
    global Levels, Mushroom
    Levels += 1
    if Levels == 2:
        tiles.set_current_tilemap(tilemap("""
            level8
            """))
        spawnNewEnemies()
        FireEffectOverLava()
        sprites.destroy_all_sprites_of_kind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img("""
                ................................
                ................................
                ..........bbbbbbbbbbbb..........
                .......bbb331111333333bbb.......
                .....cbb3331111113333333bbb.....
                ....cb33333311113333333111db....
                ...cb3111133333333333311111db...
                ..cbb1111113333333333311111ddc..
                .cbbd1111113333333333331111ddbc.
                cbbbdd11111333333111333311ddbbbc
                cbbbdddd1133333311111333bbbbbbbc
                ccbbbddddbbb33331111dbbbbbbbbbcc
                .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
                ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
                .....cccccccccccccccccccccc.....
                ..........bbbdddd11dbb..........
                """),
            SpriteKind.BouncePad)
        tiles.place_on_tile(Hero, tiles.get_tile_location(0, 6))
        tiles.place_on_tile(Mushroom, tiles.get_tile_location(18, 18))
        HeroStatusBar.value = 100
        game.splash("Level Two", "Well Done")
        game.splash("On this level you can receive a power up from one of the hidden chests")
        game.splash("But if you choose one you can not choose the other")
    elif Levels == 3:
        tiles.set_current_tilemap(tilemap("""
            level7
            """))
        spawnNewEnemies()
        FireEffectOverLava()
        SpawnEnemyBosses()
        tiles.place_on_tile(Hero, tiles.get_tile_location(0, 7))
        sprites.destroy_all_sprites_of_kind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img("""
                ................................
                ................................
                ..........bbbbbbbbbbbb..........
                .......bbb331111333333bbb.......
                .....cbb3331111113333333bbb.....
                ....cb33333311113333333111db....
                ...cb3111133333333333311111db...
                ..cbb1111113333333333311111ddc..
                .cbbd1111113333333333331111ddbc.
                cbbbdd11111333333111333311ddbbbc
                cbbbdddd1133333311111333bbbbbbbc
                ccbbbddddbbb33331111dbbbbbbbbbcc
                .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
                ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
                .....cccccccccccccccccccccc.....
                ..........bbbdddd11dbb..........
                """),
            SpriteKind.BouncePad)
        HeroStatusBar.value = 100
        tiles.place_on_tile(Mushroom, tiles.get_tile_location(2, 18))
        game.splash("Level Three", "Well Done")
    else:
        game.game_over(True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile11
        """),
    on_overlap_tile6)

def on_overlap_tile7(sprite12, location7):
    global Levels, Mushroom
    Levels += 1
    if Levels == 2:
        tiles.set_current_tilemap(tilemap("""
            level8
            """))
        spawnNewEnemies()
        FireEffectOverLava()
        sprites.destroy_all_sprites_of_kind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img("""
                ................................
                ................................
                ..........bbbbbbbbbbbb..........
                .......bbb331111333333bbb.......
                .....cbb3331111113333333bbb.....
                ....cb33333311113333333111db....
                ...cb3111133333333333311111db...
                ..cbb1111113333333333311111ddc..
                .cbbd1111113333333333331111ddbc.
                cbbbdd11111333333111333311ddbbbc
                cbbbdddd1133333311111333bbbbbbbc
                ccbbbddddbbb33331111dbbbbbbbbbcc
                .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
                ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
                .....cccccccccccccccccccccc.....
                ..........bbbdddd11dbb..........
                """),
            SpriteKind.BouncePad)
        tiles.place_on_tile(Hero, tiles.get_tile_location(0, 6))
        tiles.place_on_tile(Mushroom, tiles.get_tile_location(18, 18))
        HeroStatusBar.value = 100
        game.splash("Level Two", "Well Done")
        game.splash("On this level you can receive a power up from one of the hidden chests")
        game.splash("But if you choose one you can not choose the other")
    elif Levels == 3:
        tiles.set_current_tilemap(tilemap("""
            level7
            """))
        spawnNewEnemies()
        FireEffectOverLava()
        SpawnEnemyBosses()
        tiles.place_on_tile(Hero, tiles.get_tile_location(0, 7))
        sprites.destroy_all_sprites_of_kind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img("""
                ................................
                ................................
                ..........bbbbbbbbbbbb..........
                .......bbb331111333333bbb.......
                .....cbb3331111113333333bbb.....
                ....cb33333311113333333111db....
                ...cb3111133333333333311111db...
                ..cbb1111113333333333311111ddc..
                .cbbd1111113333333333331111ddbc.
                cbbbdd11111333333111333311ddbbbc
                cbbbdddd1133333311111333bbbbbbbc
                ccbbbddddbbb33331111dbbbbbbbbbcc
                .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
                ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
                .....cccccccccccccccccccccc.....
                ..........bbbdddd11dbb..........
                """),
            SpriteKind.BouncePad)
        HeroStatusBar.value = 100
        tiles.place_on_tile(Mushroom, tiles.get_tile_location(2, 18))
        game.splash("Level Three", "Well Done")
    else:
        game.game_over(True)
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.collectible_insignia,
    on_overlap_tile7)

def on_on_overlap6(sprite13, otherSprite6):
    global invincible
    if invincible == 0:
        invincible = 1
        HeroStatusBar.value += -12.5
        for index3 in range(4):
            Hero.set_flag(SpriteFlag.INVISIBLE, True)
            pause(100)
            Hero.set_flag(SpriteFlag.INVISIBLE, False)
            pause(100)
        invincible = 0
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap6)

Fire: Sprite = None
EnemyBossesProjectile: Sprite = None
statusbarenemybasic: StatusBarSprite = None
enemyBasic: Sprite = None
FireEffect: Sprite = None
BulletLeft: Sprite = None
HeroPowerUpBulletLeftWater: Sprite = None
HeroPowerUpBulletLeftFire: Sprite = None
BulletRight: Sprite = None
HeroPowerUpBulletRightWater: Sprite = None
HeroPowerUpBulletRightFire: Sprite = None
statusbarenemybosses: StatusBarSprite = None
EnemyBosses: Sprite = None
Levels = 0
HeroFirePowerUp = 0
HeroWaterPowerUp = 0
BulletCooldownRight = 0
BulletCooldownLeft = 0
invincible = 0
HeroStatusBar: StatusBarSprite = None
Hero: Sprite = None
Mushroom: Sprite = None
scene.set_background_image(img("""
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
    9999999999999999999999111199999999999999999999999999999999999999999999999999999999999999999999999999999911119999999999999999999999999999999999999999999999999999
    9999999999999999999991111119999999999999999999999999999999999999999999999999999999999999999999999999999111111999999999999999999999999999999999999999999999999999
    9999999999999999999991111119911999999999999999999999999999999999999999999999999999999999999999999999999111111991199999999999999999999999999999999999999999999999
    9999999999999999991111111119111119999999999999999999999999999999999999999999999999999999999999999999111111111911111999999999999999999999999999999999999999999999
    9999999999999999911111111111111119999999999999999999999999999999999999999999999999999999999999999991111111111111111999999999999999999999999999999999999999999999
    9999999999999999111111111111111111199999999999999999999999999999999999999999999999999999999999999911111111111111111119999999999999999999999999999999999999999999
    9999999999999999111111111111111111119999999999999999999999999999999999999999999999999999999999999911111111111111111111999999999999999999999999999999999999999999
    9999999999999999911111111111111111119991199999999999999999999999999999999999999999999999999999999991111111111111111111999119999999999999999999999999999999999999
    9999999999999111191111111111111111119911111999999999999999999999999999999999999999999999999999911119111111111111111111991111199999999999999999999999999999999999
    9999999999991111119111111111111111199911111999999999999999999999999999999999999999999999999999111111911111111111111119991111199999999999999999999999999999999999
    9999999999991111111111111111111111911111111199999999999999999999999999999999999999999999999999111111111111111111111191111111119999999999999999999999999999999999
    9999999999991111111111111111111111111111111199999999999999999999999999999999999999999999999999111111111111111111111111111111119999999999999999999999999999999999
    9999999999999111111111111111111111111111111199999999999999999999999999999999999999999999999999911111111111111111111111111111119999999999999999999999999999999999
    9911199991111911111111111111111111111111111991199999999999991111999999999999999999991119999111191111111111111111111111111111199119999999999999111199999999999999
    9111119911111111111111111111111111111111111911119999999999911111199999999999999999911111991111111111111111111111111111111111191111999999999991111119999999999999
    9111119111111111111111111111111111111111111911119999999999911111191119999999999999911111911111111111111111111111111111111111191111999999999991111119111999999999
    9911111111111111111111111111111111111111111111119999999999999111111111999999999999991111111111111111111111111111111111111111111111999999999999911111111199999999
    9111111111111111111111111111111111111111111111199999999911119111111111999999999999911111111111111111111111111111111111111111111119999999991111911111111199999999
    1111111111111111111111111111111111111111111111119999999111111111111119999999999199111111111dd1111111111111111111111111111111111111999999911111111111111999999999
    1111111111111111111111111111111111111111111111111911199111111111111111111999999ddd111111111ddd111111111111111111111111111111111111191119911111111111111111199999
    1111111111111111111111111111111111111111111111111111111111111111111111111199991ddd111111111ddd111111111111111111111111111111111111111111111111111111111111119999
    11111111111111111111111111111111111111111111111111111111111111111111111111999ddddddd111111ddddd11111111111111111111111111111111111111111111111111111111111119999
    11111111111111111111111111111111111111111ddddddddd111111111111111111111111111ddddddd111111ddddd111111111111111111111111111111111111111111dddddddddd1111111111111
    11111111111111111111111111111111111111111ddddddddd111111111111111111111111111ddddddd111111ddddd111111111111111111111111111111111111111111dddddddddd1111111111111
    1111111111111111111ddd1111111111111111111d11dddddd111111111111111111111111111d11dddd11111ddddddd11111111111111111111dd1111111111111111111dd1d1ddddd1111111111111
    111111111111111111ddddd111111111111111111ddddddd1d111111111111111111111111111ddddddd11111ddddddd1111111111111111111dddd111111111111111111dddddd11dd1111111111111
    11111111111111111dddddd111111111111111111ddddddddd1111111111d11111111ddddd111d1ddddd11111ddddddd11111111111111111dddddd111111111111111111dddddddddd1111111111111
    11111111111111111ddd1d111111d111111111111ddddddddd111111111dd11111111ddddd111ddddddd11111ddddddd11111111111111111ddd1d111111dd11111111111dddd1ddddd11111111dd111
    11111111111111111dddddd11111d111111111111ddddddd1d111111111dd11111111ddddd111ddddddd11111ddddddd11111111111111111dddddd11111dd11111111111ddddddd1dd11111111dd111
    11111111ddd111111dd11d11111ddd11111111111ddddddddd11dddddd1dd11111111ddddd111ddddddd11111ddddddd111111111dd111111ddd1d11111ddd11111111111dddddddddd1ddddddddd111
    d1dd1111ddddddddddd1ddd111ddddd1111111111ddddddd1d11d11ddd1dd111111111dd1dd11ddddddd111dddddddddd1dd1111ddddddddddddd1d1111dddd1111111111dddddd11dd1d11dddddd111
    dddd11111d1dd1ddddddddd111ddddd1111111111ddddddddd11dddd1d1dd11111111dddddd11dd1dddd111ddddddddddddd1111dd1ddd1dddddddd1111dddd1111111111dddddddddd1dddd1dddd111
    dd1d11111ddd1111ddddddd111ddddd1111111111ddddddddd11dddd1dddd11111111dddddd11ddddddd111ddddddddddd1d1111dddd1d11ddddddd1111dddd1111111111dddddddddd1dddd1dddd111
    dddd1111dddddddddddddddd11dddddd11dd1dd1ddddddddddd1d11dddddd11111111dddddd11ddddddd111ddddddddddddd1111dddddddddddddddd11dddddd111d11ddddddddddddd1d11dddddd111
    dd1d1111dddddddddddddddd11dddddd11ddddddddddddddddd1ddddddddd11d11d11dddddd11ddddddd111ddddddddddd1d1111dddddddddddddddd11dddddd111dddddddddddddddd1ddddddddd111
    ddddd1dd1d1ddddddddddddd11ddddddd1dddd11ddddddddddddd11bbddddddd1ddd11dd1dd11ddddddd111ddddddddddddddd1ddd1ddddddddddddd11ddddddd111d11ddddddbddddddd11bbbddd1dd
    ddddd1dddddddddddddddddddd1dddddd1dddddddddbbbdddddddddbbbdddddd1ddd1dddddd11ddddddd111ddddddddddddddd1dddddddddddddddddddddddddd1ddddddddddbbdddddddddbbbddd1dd
    ddddd1ddddddddddddddddddddddddddd1dddddddddbbbdddddddddbbbdddddddddddddddddddddddddd111ddddddddddddddd1dddddddddddddddddddddddddd1ddddddddddbbdddddddddbbbdddddd
    ddddd1ddddddddddddddddddddddddddd1dddddddbbbbbbbddddddbbbbbddddddddddddddddddddddddddd1ddddddddddddddd1dddddddddddddddddddddddddd1d1ddddddbbbbbbbdddddbbbbbddddd
    dddddbbbbbbbbbddddddddddddddddddd1dddddddbbbbbbbddddddbbbbbddddddddddddddddddddddddddd1ddddddddddddddbbbbbbbbbbdddddddddddddddddd1ddddddddbbbbbbbdddddbbbbbddddd
    dddddbbbbbbbbbddddddddddddddddddd1dddddddbbbbbbbddddddbbbbbddddddddddddddddddddddddddd1ddddddddddddddbbbbbbbbbbdddddddddddddddddd1ddddddddbbbbbbbdddddbbbbbddddd
    dddddbddbbbbbbddddddddddddddddddd1dddddddbddbbbbdddddbbbbbbbdd111dddddddddddddddbbdddd1ddddddddddddddbbdbdbbbbbdddddddddddddddddd1ddddddddbbbbbbbddddbbbbbbbb11d
    dddddbbbbbbbdbddddddddddddddddddd1dddddddbbbbbbbdddddbbbbbbbddd11ddddddddddddddbbbbddd1ddddddddddddddbbbbbbddbbdddddddddddddddddd1ddddddddbbbbbbbddddbbbbbbbbddd
    dddddbbbbbbbbbddddddddddbddddddddbbbbbdddbdbbbbbdddddbbbbbbbddddddddddd1dddddbbbbbbddd1ddddddddddddddbbbbbbbbbbdddddddddddddddddddbbbbddddbbbdbbbddddbbbbbbbbddd
    dddddbbbbbbbbbdddddddddbbddddddddbbbbbdddbbbbbbbdddddbbbbbbbdd1ddddddddddddddbbbdbddddddbbdddddddddddbbbbdbbbbbddddddddbbdddddddddbbbbddddbbbdbbbddddbbbbbbbbd1d
    dddddbbbbbbbdbdddddddddbbddddddddbbbbbdddbbbbbbbdddddbbbbbbbdd111ddddddddddddbbbbbbdddddbbdddddddddddbbbbbbbdbbddddddddbbddddddddbbbbbbdddbbbbbbbddddbbbbbbbb11d
    dddddbbbbbbbbbddbbbbbbdbbddddddddbbbbbdddbbbbbbbdddddbbbbbbbdddddddddbb1dddddbbbdbdddddbbbdddddddddddbbbbbbbbbbdbbbbbbbbbddddddddbbbbbbdddbbbdbbbddddbbbbbbbbddd
    dddddbbbbbbbdbddbddbbbdbbdddddddddbbdbbddbbbbbbbdddbbbbbbbbbbdbbddddbbbbbbbbbbbbbdbddddbbbbddddddddddbbbbbbddbbdbddbbbbbbddddddddbbbbbbbddbbbbbbbddbbbbbbbbbbbbb
    dddddbbbbbbbbbddbbbbdbdbbddddddddbbbbbbddbbdbbbbdddbbbbbbbbbbbbbddddbbdbbbdbbbbbbbbddddbbbbddddddddddbbbbbbbbbbdbbbbdbbbbddddddddbbbbbbbddbbbbdbbddbbbbbbbbbbbbb
    dddddbbbbbbbbbddbbbbdbbbbddddddddbbbbbbddbbbbbbbdddbbbbbbbbbbbdbddddbbbbdbddbbbbbbbddddbbbbddddddddddbbbbbbbbbbdbbbbdbbbbddddddddbbbbbbbddbbbbbbbddbbbbbbbbbbbbb
    dbbdbbbbbbbbbbbdbddbbbbbbddddddddbbbbbbddbbbbbbbdddbbbbbbbbbbbbbddddbbbbbbbbbbbbbbbbddbbbbbbdddbddbbbbbbbbbbbbbdbddbbbbbbddddddddbbbbbbbddbbbbbbbddbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbdbbbbbbbbbddbddbddbbbbbbddbbbbbbbdddbbbbbbbbbbbdbddddbbbbbbbbbbbbbbbbddbbbbbbdddbbbbbbbbbbbbbbbbdbbbbbbbbbdddddbddbbbbbbbddbbbbbbbddbbbbbbbbbbbbb
    bbddbbbbbbbbbbbbbddddbbbbbbbdbbbddbbdbbddbbbbbbbdddbbbbbbbbbbbbbbbdbbbdbbbbbbbbbbbbbddbbbbbbbdddbddbbbbbbbbbbbbbbddbdbbbbdbbdbbbdbbbbbbbddbbbbbbbddbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbdbbbbbbddbbbbbbbdddbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbdbbbbbbbbbbbddbbbbdbbddbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdddbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbddbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbdddbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbddbdbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbddbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbdddbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbddbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbdbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
    bbbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbbbbbbbb7bbbbbbbbbbbbbbbb7bbbbb
    bbbbbb7bbb77bbbbb77bbbb7bbb7bbbb7b77bbb7bbbbbb7bbb77bbbbb77bbbb7bbb7bbbb7b77bbb7bbbbbb7bbb77bbbbb77bbbb7bbb7bbbb7b77bbb7bbbbbb7bbb77bbbbb77bbbb7bbb7bbbb7b77bbb7
    bb7bbb77b77bb7bbb77bbb77bbb77bbb7bb77b77bb7bbb77b77bb7bbb77bbb77bbb77bbb7bb77b77bb7bbb77b77bb7bbb77bbb77bbb77bbb7bb77b77bb7bbb77b77bb7bbb77bbb77bbb77bbb7bb77b77
    bb77bb77b77bb77bbb77b77bbbb77b7b77b7777bbb77bb77b77bb77bbb77b77bbbb77b7b77b7777bbb77bb77b77bb77bbb77b77bbbb77b7b77b7777bbb77bb77b77bb77bbb77b77bbbb77b7b77b7777b
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    7777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777777
    """))
tiles.set_current_tilemap(tilemap("""
    level0
    """))
Mushroom = sprites.create(img("""
        ................................
        ................................
        ..........bbbbbbbbbbbb..........
        .......bbb331111333333bbb.......
        .....cbb3331111113333333bbb.....
        ....cb33333311113333333111db....
        ...cb3111133333333333311111db...
        ..cbb1111113333333333311111ddc..
        .cbbd1111113333333333331111ddbc.
        cbbbdd11111333333111333311ddbbbc
        cbbbdddd1133333311111333bbbbbbbc
        ccbbbddddbbb33331111dbbbbbbbbbcc
        .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
        ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
        .....cccccccccccccccccccccc.....
        ..........bbbdddd11dbb..........
        """),
    SpriteKind.BouncePad)
Hero = sprites.create(img("""
        . . . . . . f f f f . . . . . .
        . . . . f f f 2 2 f f f . . . .
        . . . f f f 2 2 2 2 f f f . . .
        . . f f f e e e e e e f f f . .
        . . f f e 2 2 2 2 2 2 e e f . .
        . . f e 2 f f f f f f 2 e f . .
        . . f f f f e e e e f f f f . .
        . f f e f b f 4 4 f b f e f f .
        . f e e 4 1 f d d f 1 4 e e f .
        . . f e e d d d d d d e e f . .
        . . . f e e 4 4 4 4 e e f . . .
        . . e 4 f 2 2 2 2 2 2 f 4 e . .
        . . 4 d f 2 2 2 2 2 2 f d 4 . .
        . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
        . . . . . f f f f f f . . . . .
        . . . . . f f . . f f . . . . .
        """),
    SpriteKind.player)
tiles.place_on_tile(Hero, tiles.get_tile_location(0, 5))
tiles.place_on_tile(Mushroom, tiles.get_tile_location(27, 18))
HeroStatusBar = statusbars.create(60, 10, StatusBarKind.health)
HeroStatusBar.set_color(7, 2, 7)
HeroStatusBar.set_status_bar_flag(StatusBarFlag.SMOOTH_TRANSITION, True)
HeroStatusBar.set_bar_border(1, 15)
HeroStatusBar.set_offset_padding(-43, 5)
HeroStatusBar.position_direction(CollisionDirection.BOTTOM)
FireEffectOverLava()
spawnNewEnemies()
controller.move_sprite(Hero, 100, 0)
scene.camera_follow_sprite(Hero)
Hero.ay = 250
invincible = 0
BulletCooldownLeft = 0
BulletCooldownRight = 0
HeroWaterPowerUp = 0
HeroFirePowerUp = 0
Levels = 1
game.splash("Welcome to heaven")
game.splash("Press Q/A to shoot left", "Press E/B to shoot right")

def on_forever():
    for value4 in sprites.all_of_kind(SpriteKind.enemy):
        if value4.x < Hero.x:
            characterAnimations.loop_frames(value4,
                [img("""
                        . . . . c c c c c c c . . . . .
                        . . . c 6 7 7 7 7 7 6 c . . . .
                        . . c 6 7 c 6 6 6 6 c 7 c . . .
                        . . c 7 7 6 f 6 6 f 6 7 6 c . .
                        . . c 7 7 7 7 7 7 7 7 7 7 c . .
                        . . f 7 7 7 6 1 f f 1 8 7 f . .
                        . . f 7 7 7 f 1 f f 1 f 6 f . .
                        . . f 6 7 7 f 2 2 2 2 f f . . .
                        . . c f 6 7 7 2 2 2 2 f c c . .
                        . c 7 7 c c 7 7 7 7 7 7 7 7 c .
                        c 7 7 7 6 c f 7 7 7 7 1 1 1 7 c
                        c c 6 6 6 c c f 6 7 1 1 1 1 1 f
                        . . c 6 6 6 c 6 6 1 1 1 1 1 1 f
                        . . c 6 6 6 6 6 6 1 1 1 1 1 6 f
                        . . . c 6 6 6 6 1 1 1 1 1 6 f .
                        . . . . c c c c c c c c f f . .
                        """),
                    img("""
                        . . . c c c c c c c . . . . . .
                        . . c 7 f f 6 6 f f c . . . . .
                        . c 6 7 6 6 6 6 6 6 7 c . . . .
                        . c 7 7 7 7 7 7 7 7 7 7 c . . .
                        . c 7 7 7 6 1 f f 1 8 7 c . . .
                        . f 7 7 7 f 1 f f 1 f 6 f . . .
                        . f 7 7 7 f 2 2 2 2 f 6 f . . .
                        . f 6 7 7 f 2 2 2 2 f 6 c c . .
                        . . c f 7 7 2 2 2 2 7 7 7 7 c .
                        . c 7 7 c c 7 7 7 7 7 1 1 1 7 c
                        c 7 7 7 6 c f 7 7 7 1 1 1 1 1 f
                        c c 6 6 6 c c f 6 1 1 1 1 1 1 f
                        . . c 6 6 6 c 6 6 1 1 1 1 1 6 f
                        . . c 6 6 6 6 6 6 1 1 1 1 1 6 f
                        . . . c 6 6 6 6 6 1 1 1 1 6 f .
                        . . . . c c c c c c c c f f . .
                        """),
                    img("""
                        . . . c c c c c c c . . . . . .
                        . . c 7 f f 6 6 f f c . . . . .
                        . c 6 7 6 6 6 6 6 6 7 c . . . .
                        . c 7 7 7 7 7 7 7 7 7 7 c . . .
                        . c 7 7 7 6 1 f f 1 8 7 c . . .
                        . f 7 7 7 f 1 f f 1 f 6 f . . .
                        . f 7 7 7 f 2 2 2 2 f 6 f . . .
                        . f 6 7 7 f 2 2 2 2 f 6 c c . .
                        . . c f 7 7 2 2 2 2 7 7 7 7 c .
                        . c 7 7 c c 7 7 7 7 7 1 1 1 7 c
                        c 7 7 7 6 c f 7 7 7 1 1 1 1 1 f
                        c c 6 6 6 c c f 6 1 1 1 1 1 1 f
                        . . c 6 6 6 c 6 6 1 1 1 1 1 6 f
                        . . c 6 6 6 6 6 6 1 1 1 1 1 6 f
                        . . . c 6 6 6 6 6 1 1 1 1 6 f .
                        . . . . c c c c c c c c f f . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        c c c c c . . . . . . . . . . .
                        c 6 7 7 7 c c . . . . . . . . .
                        . c c 7 7 7 c c . . . . . . . .
                        . . . c 7 7 6 c . . . . . . . .
                        . . . c 6 6 6 c . . . . . . . .
                        . . c c 6 6 6 c c c c c c . . .
                        . c 6 6 6 c c 6 7 7 7 7 6 c . .
                        c c 6 6 6 c 7 7 7 7 7 7 7 7 c .
                        c 6 6 6 c 6 7 7 7 7 7 7 7 7 6 c
                        c 6 6 6 c 7 7 7 c 6 6 6 6 c 7 c
                        c 6 6 6 f 7 7 7 c c 6 6 c c 7 f
                        c 6 6 6 f 7 7 7 6 f 6 6 f 6 7 f
                        . c c 6 6 f 6 7 c 1 f f c 1 c .
                        . . . c c c c c c c c c c c c .
                        """),
                    img("""
                        c c c c c . . . . . . . . . . .
                        c 6 7 7 7 c c . . . . . . . . .
                        . c c 7 7 7 c c . . . . . . . .
                        . . . c 7 7 6 c . . . . . . . .
                        . . . c 6 6 6 c . . . . . . . .
                        . . c c 6 6 6 c . . . . . . . .
                        . c c 6 6 6 c c c c c c c . . .
                        . c 6 6 6 c c 6 7 7 7 7 6 c . .
                        c c 6 6 6 c 7 7 7 7 7 7 7 7 c .
                        c 6 6 6 c 6 7 7 7 7 7 7 7 7 6 c
                        c 6 6 6 c 7 7 7 c 6 6 6 6 c 7 c
                        c 6 6 6 f 7 7 7 c c 6 6 c c 7 f
                        c 6 6 6 f 7 7 7 6 f 6 6 f 6 7 f
                        . c 6 6 f 6 7 7 7 7 7 7 7 7 f .
                        . c c 6 6 f 6 7 c 1 f f c 1 c .
                        . . . c c c c c c c c c c c c .
                        """),
                    img("""
                        c c c c c . . . . . . . . . . .
                        c 6 7 7 7 c c . . . . . . . . .
                        . c c 7 7 7 c c . . . . . . . .
                        . . . c 7 7 6 c . . . . . . . .
                        . . . c 6 6 6 c . . . . . . . .
                        . . c c 6 6 6 c . . . . . . . .
                        . c c 6 6 6 c c c c c c c . . .
                        . c 6 6 6 c c 6 7 7 7 7 6 c . .
                        c c 6 6 6 c 7 7 7 7 7 7 7 7 c .
                        c 6 6 6 c 6 7 7 7 7 7 7 7 7 6 c
                        c 6 6 6 c 7 7 7 c 6 6 6 6 c 7 c
                        c 6 6 6 f 7 7 7 c c 6 6 c c 7 f
                        c 6 6 6 f 7 7 7 6 f 6 6 f 6 7 f
                        . c 6 6 f 6 7 7 7 7 7 7 7 7 f .
                        . c c 6 6 f 6 7 c 1 f f c 1 c .
                        . . . c c c c c c c c c c c c .
                        """)],
                250,
                characterAnimations.rule(Predicate.NOT_MOVING))
        else:
            characterAnimations.loop_frames(value4,
                [img("""
                        . . . . . c c c c c c c . . . .
                        . . . . c 6 7 7 7 7 7 6 c . . .
                        . . . c 7 c 6 6 6 6 c 7 6 c . .
                        . . c 6 7 6 f 6 6 f 6 7 7 c . .
                        . . c 7 7 7 7 7 7 7 7 7 7 c . .
                        . . f 7 8 1 f f 1 6 7 7 7 f . .
                        . . f 6 f 1 f f 1 f 7 7 7 f . .
                        . . . f f 2 2 2 2 f 7 7 6 f . .
                        . . c c f 2 2 2 2 7 7 6 f c . .
                        . c 7 7 7 7 7 7 7 7 c c 7 7 c .
                        c 7 1 1 1 7 7 7 7 f c 6 7 7 7 c
                        f 1 1 1 1 1 7 6 f c c 6 6 6 c c
                        f 1 1 1 1 1 1 6 6 c 6 6 6 c . .
                        f 6 1 1 1 1 1 6 6 6 6 6 6 c . .
                        . f 6 1 1 1 1 1 6 6 6 6 c . . .
                        . . f f c c c c c c c c . . . .
                        """),
                    img("""
                        . . . . . . c c c c c c c . . .
                        . . . . . c f f 6 6 f f 7 c . .
                        . . . . c 7 6 6 6 6 6 6 7 6 c .
                        . . . c 7 7 7 7 7 7 7 7 7 7 c .
                        . . . c 7 8 1 f f 1 6 7 7 7 c .
                        . . . f 6 f 1 f f 1 f 7 7 7 f .
                        . . . f 6 f 2 2 2 2 f 7 7 7 f .
                        . . c c 6 f 2 2 2 2 f 7 7 6 f .
                        . c 7 7 7 7 2 2 2 2 7 7 f c . .
                        c 7 1 1 1 7 7 7 7 7 c c 7 7 c .
                        f 1 1 1 1 1 7 7 7 f c 6 7 7 7 c
                        f 1 1 1 1 1 1 6 f c c 6 6 6 c c
                        f 6 1 1 1 1 1 6 6 c 6 6 6 c . .
                        f 6 1 1 1 1 1 6 6 6 6 6 6 c . .
                        . f 6 1 1 1 1 6 6 6 6 6 c . . .
                        . . f f c c c c c c c c . . . .
                        """),
                    img("""
                        . . . . . . c c c c c c c . . .
                        . . . . . c f f 6 6 f f 7 c . .
                        . . . . c 7 6 6 6 6 6 6 7 6 c .
                        . . . c 7 7 7 7 7 7 7 7 7 7 c .
                        . . . c 7 8 1 f f 1 6 7 7 7 c .
                        . . . f 6 f 1 f f 1 f 7 7 7 f .
                        . . . f 6 f 2 2 2 2 f 7 7 7 f .
                        . . c c 6 f 2 2 2 2 f 7 7 6 f .
                        . c 7 7 7 7 2 2 2 2 7 7 f c . .
                        c 7 1 1 1 7 7 7 7 7 c c 7 7 c .
                        f 1 1 1 1 1 7 7 7 f c 6 7 7 7 c
                        f 1 1 1 1 1 1 6 f c c 6 6 6 c c
                        f 6 1 1 1 1 1 6 6 c 6 6 6 c . .
                        f 6 1 1 1 1 1 6 6 6 6 6 6 c . .
                        . f 6 1 1 1 1 6 6 6 6 6 c . . .
                        . . f f c c c c c c c c . . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . c c c c c
                        . . . . . . . . . c c 7 7 7 6 c
                        . . . . . . . . c c 7 7 7 c c .
                        . . . . . . . . c 6 7 7 c . . .
                        . . . . . . . . c 6 6 6 c . . .
                        . . . c c c c c c 6 6 6 c c . .
                        . . c 6 7 7 7 7 6 c c 6 6 6 c .
                        . c 7 7 7 7 7 7 7 7 c 6 6 6 c c
                        c 6 7 7 7 7 7 7 7 7 6 c 6 6 6 c
                        c 7 c 6 6 6 6 c 7 7 7 c 6 6 6 c
                        f 7 c c 6 6 c c 7 7 7 f 6 6 6 c
                        f 7 6 f 6 6 f 6 7 7 7 f 6 6 6 c
                        . c 1 c f f 1 c 7 6 f 6 6 c c .
                        . c c c c c c c c c c c c . . .
                        """),
                    img("""
                        . . . . . . . . . . . c c c c c
                        . . . . . . . . . c c 7 7 7 6 c
                        . . . . . . . . c c 7 7 7 c c .
                        . . . . . . . . c 6 7 7 c . . .
                        . . . . . . . . c 6 6 6 c . . .
                        . . . . . . . . c 6 6 6 c c . .
                        . . . c c c c c c c 6 6 6 c c .
                        . . c 6 7 7 7 7 6 c c 6 6 6 c .
                        . c 7 7 7 7 7 7 7 7 c 6 6 6 c c
                        c 6 7 7 7 7 7 7 7 7 6 c 6 6 6 c
                        c 7 c 6 6 6 6 c 7 7 7 c 6 6 6 c
                        f 7 c c 6 6 c c 7 7 7 f 6 6 6 c
                        f 7 6 f 6 6 f 6 7 7 7 f 6 6 6 c
                        . f 7 7 7 7 7 7 7 7 6 f 6 6 c .
                        . c 1 c f f 1 c 7 6 f 6 6 c c .
                        . c c c c c c c c c c c c . . .
                        """),
                    img("""
                        . . . . . . . . . . . c c c c c
                        . . . . . . . . . c c 7 7 7 6 c
                        . . . . . . . . c c 7 7 7 c c .
                        . . . . . . . . c 6 7 7 c . . .
                        . . . . . . . . c 6 6 6 c . . .
                        . . . . . . . . c 6 6 6 c c . .
                        . . . c c c c c c c 6 6 6 c c .
                        . . c 6 7 7 7 7 6 c c 6 6 6 c .
                        . c 7 7 7 7 7 7 7 7 c 6 6 6 c c
                        c 6 7 7 7 7 7 7 7 7 6 c 6 6 6 c
                        c 7 c 6 6 6 6 c 7 7 7 c 6 6 6 c
                        f 7 c c 6 6 c c 7 7 7 f 6 6 6 c
                        f 7 6 f 6 6 f 6 7 7 7 f 6 6 6 c
                        . f 7 7 7 7 7 7 7 7 6 f 6 6 c .
                        . c 1 c f f 1 c 7 6 f 6 6 c c .
                        . c c c c c c c c c c c c . . .
                        """)],
                250,
                characterAnimations.rule(Predicate.NOT_MOVING))
forever(on_forever)

def on_forever2():
    if HeroFirePowerUp == 1:
        characterAnimations.loop_frames(Hero,
            [img("""
                    . . . . . . f f f f f f . . . .
                    . . . . f f 2 2 2 2 f 2 f . . .
                    . . . f f 2 4 4 4 f 2 2 2 f . .
                    . . . f 2 4 4 f f 5 5 5 5 f . .
                    . . . f f f f 5 5 2 2 2 2 5 f .
                    . . . f 2 2 2 2 f f f f 5 2 f .
                    . . f f f f f f f 2 2 2 f f f .
                    . . f f 2 4 4 2 b f 4 4 2 2 f .
                    . . f 2 2 4 d 4 1 f d d 2 f . .
                    . . . f 2 2 2 4 d d d d f . . .
                    . . . . f f 2 2 4 4 4 5 f . . .
                    . . . . . 4 5 5 e 2 2 2 f . . .
                    . . . . . 2 5 5 e 2 2 2 f . . .
                    . . . . . f 2 2 f 4 5 5 f . . .
                    . . . . . . f f f f f f . . . .
                    . . . . . . . f f f . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f f f . . . .
                    . . . . f f 2 2 2 2 f 2 f . . .
                    . . . f f 2 4 4 4 f 2 2 2 f . .
                    . . . f 2 4 4 f f 5 5 5 5 f . .
                    . . . f f f f 5 5 2 2 2 2 5 f .
                    . . . f 2 2 2 2 f f f f 5 2 f .
                    . . f f f f f f f 2 2 2 f f f .
                    . . f f 2 4 4 2 b f 4 4 2 2 f .
                    . . f 2 2 4 d 4 1 f d d 2 f . .
                    . . . f 2 2 2 2 2 d d d f . . .
                    . . . . . f 4 5 5 e 4 2 f . . .
                    . . . . . f 2 5 5 e 2 2 f . . .
                    . . . . f f f 2 2 f 5 5 f f . .
                    . . . . f f f f f f f f f f . .
                    . . . . . f f . . . f f f . . .
                    """),
                img("""
                    . . . . . . f f f f f f . . . .
                    . . . . f f 2 2 2 2 f 2 f . . .
                    . . . f f 2 4 4 4 f 2 2 2 f . .
                    . . . f 2 4 4 f f 5 5 5 5 f . .
                    . . . f f f f 5 5 2 2 2 2 5 f .
                    . . . f 2 2 2 2 f f f f 5 2 f .
                    . . f f f f f f f 2 2 2 f f f .
                    . . f f 2 4 4 2 b f 4 4 2 2 f .
                    . . f 2 2 4 d 4 1 f d d 2 f . .
                    . . . f 2 2 2 4 d d d d f . . .
                    . . . . f f 2 2 4 4 4 2 f . . .
                    . . . . . 4 d d e 2 2 2 f . . .
                    . . . . . 2 d d e 2 2 2 f . . .
                    . . . . . f 2 2 f 4 5 5 f . . .
                    . . . . . . f f f f f f . . . .
                    . . . . . . . f f f . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f f f . . . .
                    . . . . f f 2 2 2 2 f 2 f . . .
                    . . . f f 2 4 4 4 f 2 2 2 f . .
                    . . . f 2 4 4 f f 5 5 5 5 f . .
                    . . . f f f f 5 5 2 2 2 2 5 f .
                    . . . f 2 2 2 2 f f f f 5 2 f .
                    . . f f f f f f f 2 2 2 f f f .
                    . . f f 2 4 4 2 b f 4 4 2 2 f .
                    . . f 2 2 4 d 4 1 f d d 2 f . .
                    . . . f 2 2 2 4 d d d d f . . .
                    . . . . 4 5 5 e 4 4 4 2 f . . .
                    . . . . 2 5 5 e 2 2 2 2 f . . .
                    . . . . f 2 2 f 4 4 5 5 f f . .
                    . . . . f f f f f f f f f f . .
                    . . . . . f f . . . f f f . . .
                    """)],
            500,
            characterAnimations.rule(Predicate.MOVING_RIGHT))
        characterAnimations.loop_frames(Hero,
            [img("""
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f 2 2 2 2 f f . . . .
                    . . f 2 2 2 f 4 4 4 2 f f . . .
                    . . f 5 5 5 5 f f 4 4 2 f . . .
                    . f 5 2 2 2 2 5 5 f f f f . . .
                    . f 2 5 f f f f 2 2 2 2 f . . .
                    . f f f 2 2 2 f f f f f f f . .
                    . f 2 2 4 4 f b 2 4 4 2 f f . .
                    . . f 2 d d f 1 4 d 4 2 2 f . .
                    . . . f d d d d 4 2 2 2 f . . .
                    . . . f 5 4 4 4 2 2 f f . . . .
                    . . . f 2 2 2 e 5 5 4 . . . . .
                    . . . f 2 2 2 e 5 5 2 . . . . .
                    . . . f 5 5 4 f 2 2 f . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . . . . f f f . . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f 2 2 2 2 f f . . . .
                    . . f 2 2 2 f 4 4 4 2 f f . . .
                    . . f 5 5 5 5 f f 4 4 2 f . . .
                    . f 5 2 2 2 2 5 5 f f f f . . .
                    . f 2 5 f f f f 2 2 2 2 f . . .
                    . f f f 2 2 2 f f f f f f f . .
                    . f 2 2 4 4 f b 2 4 4 2 f f . .
                    . . f 2 d d f 1 4 d 4 2 2 f . .
                    . . . f d d d 2 2 2 2 2 f . . .
                    . . . f 2 4 e 5 5 4 f . . . . .
                    . . . f 2 2 e 5 5 2 f . . . . .
                    . . f f 5 5 f 2 2 f f f . . . .
                    . . f f f f f f f f f f . . . .
                    . . . f f f . . . f f . . . . .
                    """),
                img("""
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f 2 2 2 2 f f . . . .
                    . . f 2 2 2 f 4 4 4 2 f f . . .
                    . . f 5 5 5 5 f f 4 4 2 f . . .
                    . f 5 2 2 2 2 5 5 f f f f . . .
                    . f 2 5 f f f f 2 2 2 2 f . . .
                    . f f f 2 2 2 f f f f f f f . .
                    . f 2 2 4 4 f b 2 4 4 2 f f . .
                    . . f 2 d d f 1 4 d 4 2 2 f . .
                    . . . f d d d d 4 2 2 2 f . . .
                    . . . f 2 4 4 4 2 2 f f . . . .
                    . . . f 2 2 2 e d d 4 . . . . .
                    . . . f 2 2 2 e d d 2 . . . . .
                    . . . f 5 5 4 f 2 2 f . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . . . . f f f . . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f 2 2 2 2 f f . . . .
                    . . f 2 2 2 f 4 4 4 2 f f . . .
                    . . f 5 5 5 5 f f 4 4 2 f . . .
                    . f 5 2 2 2 2 5 5 f f f f . . .
                    . f 2 5 f f f f 2 2 2 2 f . . .
                    . f f f 2 2 2 f f f f f f f . .
                    . f 2 2 4 4 f b 2 4 4 2 f f . .
                    . . f 2 d d f 1 4 d 4 2 2 f . .
                    . . . f d d d d 4 2 2 2 f . . .
                    . . . f 2 4 4 4 e 5 5 4 . . . .
                    . . . f 2 2 2 2 e 5 5 2 . . . .
                    . . f f 5 5 4 4 f 2 2 f . . . .
                    . . f f f f f f f f f f . . . .
                    . . . f f f . . . f f . . . . .
                    """)],
            500,
            characterAnimations.rule(Predicate.MOVING_LEFT))
        characterAnimations.loop_frames(Hero,
            [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 4 4 2 f f f . . .
                . . f f f 2 4 5 5 4 2 f f f . .
                . . f 2 2 4 5 5 5 5 4 2 2 f . .
                . . f 2 4 f f f f f f 4 2 f . .
                . . f f f f 2 2 2 2 f f f f . .
                . f f 2 f b f 4 4 f b f 2 f f .
                . f 2 2 4 1 f d d f 1 4 2 2 f .
                . . f 2 2 d d d d d d 2 2 f . .
                . . . f 2 2 4 4 4 4 2 2 f . . .
                . . 2 4 f 2 2 2 2 2 2 f 4 2 . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """)],
            500,
            characterAnimations.rule(Predicate.NOT_MOVING))
    elif HeroWaterPowerUp == 1:
        characterAnimations.loop_frames(Hero,
            [img("""
                    . . . . . . f f f f f f . . . .
                    . . . . f f 8 8 8 8 f 8 f . . .
                    . . . f f 8 9 9 9 f 8 8 8 f . .
                    . . . f 8 9 9 f f 9 9 9 9 f . .
                    . . . f f f f 9 9 8 8 8 8 9 f .
                    . . . f 8 8 8 8 f f f f 9 8 f .
                    . . f f f f f f f 8 8 8 f f f .
                    . . f f 8 6 6 8 b f 6 6 8 8 f .
                    . . f 8 8 6 9 6 1 f 9 9 8 f . .
                    . . . f 8 8 8 6 9 9 9 9 f . . .
                    . . . . f f 8 8 6 6 6 8 f . . .
                    . . . . . 6 9 9 c 8 8 8 f . . .
                    . . . . . 8 9 9 c 8 8 8 f . . .
                    . . . . . f 8 8 f 6 9 9 f . . .
                    . . . . . . f f f f f f . . . .
                    . . . . . . . f f f . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f f f . . . .
                    . . . . f f 8 8 8 8 f 8 f . . .
                    . . . f f 8 9 9 9 f 8 8 8 f . .
                    . . . f 8 9 9 f f 9 9 9 9 f . .
                    . . . f f f f 9 9 8 8 8 8 9 f .
                    . . . f 8 8 8 8 f f f f 9 8 f .
                    . . f f f f f f f 8 8 8 f f f .
                    . . f f 8 6 6 8 b f 6 6 8 8 f .
                    . . f 8 8 6 9 6 1 f 9 9 8 f . .
                    . . . f 8 8 8 8 8 9 9 9 f . . .
                    . . . . . f 6 9 9 c 6 8 f . . .
                    . . . . . f 8 9 9 c 8 8 f . . .
                    . . . . f f f 8 8 f 9 9 f f . .
                    . . . . f f f f f f f f f f . .
                    . . . . . f f . . . f f f . . .
                    """),
                img("""
                    . . . . . . f f f f f f . . . .
                    . . . . f f 8 8 8 8 f 8 f . . .
                    . . . f f 8 9 9 9 f 8 8 8 f . .
                    . . . f 8 9 9 f f 9 9 9 9 f . .
                    . . . f f f f 9 9 8 8 8 8 9 f .
                    . . . f 8 8 8 8 f f f f 9 8 f .
                    . . f f f f f f f 8 8 8 f f f .
                    . . f f 8 6 6 8 b f 6 6 8 8 f .
                    . . f 8 8 6 9 6 1 f 9 9 8 f . .
                    . . . f 8 8 8 6 9 9 9 9 f . . .
                    . . . . f f 8 8 6 6 6 8 f . . .
                    . . . . . 6 9 9 c 8 8 8 f . . .
                    . . . . . 8 9 9 c 8 8 8 f . . .
                    . . . . . f 8 8 f 6 9 9 f . . .
                    . . . . . . f f f f f f . . . .
                    . . . . . . . f f f . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f f f . . . .
                    . . . . f f 8 8 8 8 f 8 f . . .
                    . . . f f 8 9 9 9 f 8 8 8 f . .
                    . . . f 8 9 9 f f 9 9 9 9 f . .
                    . . . f f f f 9 9 8 8 8 8 9 f .
                    . . . f 8 8 8 8 f f f f 9 8 f .
                    . . f f f f f f f 8 8 8 f f f .
                    . . f f 8 6 6 8 b f 6 6 8 8 f .
                    . . f 8 8 6 9 6 1 f 9 9 8 f . .
                    . . . f 8 8 8 6 9 9 9 9 f . . .
                    . . . . 6 9 9 c 6 6 6 8 f . . .
                    . . . . 8 9 9 c 8 8 8 8 f . . .
                    . . . . f 8 8 f 6 6 9 9 f f . .
                    . . . . f f f f f f f f f f . .
                    . . . . . f f . . . f f f . . .
                    """)],
            500,
            characterAnimations.rule(Predicate.MOVING_RIGHT))
        characterAnimations.loop_frames(Hero,
            [img("""
                    . . . . f f f f f f . . . . . .
                    . . . f 8 f 8 8 8 8 f f . . . .
                    . . f 8 8 8 f 9 9 9 8 f f . . .
                    . . f 9 9 9 9 f f 9 9 8 f . . .
                    . f 9 8 8 8 8 9 9 f f f f . . .
                    . f 8 9 f f f f 8 8 8 8 f . . .
                    . f f f 8 8 8 f f f f f f f . .
                    . f 8 8 6 6 f b 8 6 6 8 f f . .
                    . . f 8 9 9 f 1 6 9 6 8 8 f . .
                    . . . f 9 9 9 9 6 8 8 8 f . . .
                    . . . f 8 6 6 6 8 8 f f . . . .
                    . . . f 8 8 8 c 9 9 6 . . . . .
                    . . . f 8 8 8 c 9 9 8 . . . . .
                    . . . f 9 9 6 f 8 8 f . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . . . . f f f . . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . f 8 f 8 8 8 8 f f . . . .
                    . . f 8 8 8 f 9 9 9 8 f f . . .
                    . . f 9 9 9 9 f f 9 9 8 f . . .
                    . f 9 8 8 8 8 9 9 f f f f . . .
                    . f 8 9 f f f f 8 8 8 8 f . . .
                    . f f f 8 8 8 f f f f f f f . .
                    . f 8 8 6 6 f b 8 6 6 8 f f . .
                    . . f 8 9 9 f 1 6 9 6 8 8 f . .
                    . . . f 9 9 9 8 8 8 8 8 f . . .
                    . . . f 8 6 c 9 9 6 f . . . . .
                    . . . f 8 8 c 9 9 8 f . . . . .
                    . . f f 9 9 f 8 8 f f f . . . .
                    . . f f f f f f f f f f . . . .
                    . . . f f f . . . f f . . . . .
                    """),
                img("""
                    . . . . f f f f f f . . . . . .
                    . . . f 8 f 8 8 8 8 f f . . . .
                    . . f 8 8 8 f 9 9 9 8 f f . . .
                    . . f 9 9 9 9 f f 9 9 8 f . . .
                    . f 9 8 8 8 8 9 9 f f f f . . .
                    . f 8 9 f f f f 8 8 8 8 f . . .
                    . f f f 8 8 8 f f f f f f f . .
                    . f 8 8 6 6 f b 8 6 6 8 f f . .
                    . . f 8 9 9 f 1 6 9 6 8 8 f . .
                    . . . f 9 9 9 9 6 8 8 8 f . . .
                    . . . f 8 6 6 6 8 8 f f . . . .
                    . . . f 8 8 8 c 9 9 6 . . . . .
                    . . . f 8 8 8 c 9 9 8 . . . . .
                    . . . f 9 9 6 f 8 8 f . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . . . . f f f . . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . f 8 f 8 8 8 8 f f . . . .
                    . . f 8 8 8 f 9 9 9 8 f f . . .
                    . . f 9 9 9 9 f f 9 9 8 f . . .
                    . f 9 8 8 8 8 9 9 f f f f . . .
                    . f 8 9 f f f f 8 8 8 8 f . . .
                    . f f f 8 8 8 f f f f f f f . .
                    . f 8 8 6 6 f b 8 6 6 8 f f . .
                    . . f 8 9 9 f 1 6 9 6 8 8 f . .
                    . . . f 9 9 9 9 6 8 8 8 f . . .
                    . . . f 8 6 6 6 c 9 9 6 . . . .
                    . . . f 8 8 8 8 c 9 9 8 . . . .
                    . . f f 9 9 6 6 f 8 8 f . . . .
                    . . f f f f f f f f f f . . . .
                    . . . f f f . . . f f . . . . .
                    """)],
            500,
            characterAnimations.rule(Predicate.MOVING_LEFT))
        characterAnimations.loop_frames(Hero,
            [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 8 8 f f f . . . .
                . . . f f f 8 6 6 8 f f f . . .
                . . f f f 8 6 9 9 6 8 f f f . .
                . . f 8 8 6 9 9 9 9 6 8 8 f . .
                . . f 8 6 f f f f f f 6 8 f . .
                . . f f f f 8 8 8 8 f f f f . .
                . f f 8 f b f 6 6 f b f 8 f f .
                . f 8 8 6 1 f 9 9 f 1 6 8 8 f .
                . . f 8 8 9 9 9 9 9 9 8 8 f . .
                . . . f 8 8 6 6 6 6 8 8 f . . .
                . . 8 6 f 8 8 8 8 8 8 f 6 8 . .
                . . 6 9 f 8 8 8 8 8 8 f 9 6 . .
                . . 6 6 f 6 6 9 9 6 6 f 6 6 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """)],
            500,
            characterAnimations.rule(Predicate.NOT_MOVING))
    else:
        characterAnimations.loop_frames(Hero,
            [img("""
                    . . . . . . f f f f f f . . . .
                    . . . . f f e e e e f 2 f . . .
                    . . . f f e e e e f 2 2 2 f . .
                    . . . f e e e f f e e e e f . .
                    . . . f f f f e e 2 2 2 2 e f .
                    . . . f e 2 2 2 f f f f e 2 f .
                    . . f f f f f f f e e e f f f .
                    . . f f e 4 4 e b f 4 4 e e f .
                    . . f e e 4 d 4 1 f d d e f . .
                    . . . f e e e 4 d d d d f . . .
                    . . . . f f e e 4 4 4 e f . . .
                    . . . . . 4 d d e 2 2 2 f . . .
                    . . . . . e d d e 2 2 2 f . . .
                    . . . . . f e e f 4 5 5 f . . .
                    . . . . . . f f f f f f . . . .
                    . . . . . . . f f f . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f f f . . . .
                    . . . . f f e e e e f 2 f . . .
                    . . . f f e e e e f 2 2 2 f . .
                    . . . f e e e f f e e e e f . .
                    . . . f f f f e e 2 2 2 2 e f .
                    . . . f e 2 2 2 f f f f e 2 f .
                    . . f f f f f f f e e e f f f .
                    . . f f e 4 4 e b f 4 4 e e f .
                    . . f e e 4 d 4 1 f d d e f . .
                    . . . f e e e e e d d d f . . .
                    . . . . . f 4 d d e 4 e f . . .
                    . . . . . f e d d e 2 2 f . . .
                    . . . . f f f e e f 5 5 f f . .
                    . . . . f f f f f f f f f f . .
                    . . . . . f f . . . f f f . . .
                    """),
                img("""
                    . . . . . . f f f f f f . . . .
                    . . . . f f e e e e f 2 f . . .
                    . . . f f e e e e f 2 2 2 f . .
                    . . . f e e e f f e e e e f . .
                    . . . f f f f e e 2 2 2 2 e f .
                    . . . f e 2 2 2 f f f f e 2 f .
                    . . f f f f f f f e e e f f f .
                    . . f f e 4 4 e b f 4 4 e e f .
                    . . f e e 4 d 4 1 f d d e f . .
                    . . . f e e e 4 d d d d f . . .
                    . . . . f f e e 4 4 4 e f . . .
                    . . . . . 4 d d e 2 2 2 f . . .
                    . . . . . e d d e 2 2 2 f . . .
                    . . . . . f e e f 4 5 5 f . . .
                    . . . . . . f f f f f f . . . .
                    . . . . . . . f f f . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f f f . . . .
                    . . . . f f e e e e f 2 f . . .
                    . . . f f e e e e f 2 2 2 f . .
                    . . . f e e e f f e e e e f . .
                    . . . f f f f e e 2 2 2 2 e f .
                    . . . f e 2 2 2 f f f f e 2 f .
                    . . f f f f f f f e e e f f f .
                    . . f f e 4 4 e b f 4 4 e e f .
                    . . f e e 4 d 4 1 f d d e f . .
                    . . . f e e e 4 d d d d f . . .
                    . . . . 4 d d e 4 4 4 e f . . .
                    . . . . e d d e 2 2 2 2 f . . .
                    . . . . f e e f 4 4 5 5 f f . .
                    . . . . f f f f f f f f f f . .
                    . . . . . f f . . . f f f . . .
                    """)],
            500,
            characterAnimations.rule(Predicate.MOVING_RIGHT))
        characterAnimations.loop_frames(Hero,
            [img("""
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f e e e e f f . . . .
                    . . f 2 2 2 f e e e e f f . . .
                    . . f e e e e f f e e e f . . .
                    . f e 2 2 2 2 e e f f f f . . .
                    . f 2 e f f f f 2 2 2 e f . . .
                    . f f f e e e f f f f f f f . .
                    . f e e 4 4 f b e 4 4 e f f . .
                    . . f e d d f 1 4 d 4 e e f . .
                    . . . f d d d d 4 e e e f . . .
                    . . . f e 4 4 4 e e f f . . . .
                    . . . f 2 2 2 e d d 4 . . . . .
                    . . . f 2 2 2 e d d e . . . . .
                    . . . f 5 5 4 f e e f . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . . . . f f f . . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f e e e e f f . . . .
                    . . f 2 2 2 f e e e e f f . . .
                    . . f e e e e f f e e e f . . .
                    . f e 2 2 2 2 e e f f f f . . .
                    . f 2 e f f f f 2 2 2 e f . . .
                    . f f f e e e f f f f f f f . .
                    . f e e 4 4 f b e 4 4 e f f . .
                    . . f e d d f 1 4 d 4 e e f . .
                    . . . f d d d e e e e e f . . .
                    . . . f e 4 e d d 4 f . . . . .
                    . . . f 2 2 e d d e f . . . . .
                    . . f f 5 5 f e e f f f . . . .
                    . . f f f f f f f f f f . . . .
                    . . . f f f . . . f f . . . . .
                    """),
                img("""
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f e e e e f f . . . .
                    . . f 2 2 2 f e e e e f f . . .
                    . . f e e e e f f e e e f . . .
                    . f e 2 2 2 2 e e f f f f . . .
                    . f 2 e f f f f 2 2 2 e f . . .
                    . f f f e e e f f f f f f f . .
                    . f e e 4 4 f b e 4 4 e f f . .
                    . . f e d d f 1 4 d 4 e e f . .
                    . . . f d d d d 4 e e e f . . .
                    . . . f e 4 4 4 e e f f . . . .
                    . . . f 2 2 2 e d d 4 . . . . .
                    . . . f 2 2 2 e d d e . . . . .
                    . . . f 5 5 4 f e e f . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . . . . f f f . . . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . f f f f f f . . . . . .
                    . . . f 2 f e e e e f f . . . .
                    . . f 2 2 2 f e e e e f f . . .
                    . . f e e e e f f e e e f . . .
                    . f e 2 2 2 2 e e f f f f . . .
                    . f 2 e f f f f 2 2 2 e f . . .
                    . f f f e e e f f f f f f f . .
                    . f e e 4 4 f b e 4 4 e f f . .
                    . . f e d d f 1 4 d 4 e e f . .
                    . . . f d d d d 4 e e e f . . .
                    . . . f e 4 4 4 e d d 4 . . . .
                    . . . f 2 2 2 2 e d d e . . . .
                    . . f f 5 5 4 4 f e e f . . . .
                    . . f f f f f f f f f f . . . .
                    . . . f f f . . . f f . . . . .
                    """)],
            500,
            characterAnimations.rule(Predicate.MOVING_LEFT))
        characterAnimations.loop_frames(Hero,
            [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """)],
            500,
            characterAnimations.rule(Predicate.NOT_MOVING))
forever(on_forever2)

def on_forever3():
    if Hero.overlaps_with(Mushroom):
        Hero.vy = -250
        Mushroom.set_image(img("""
            ................................
            ................................
            ..........bbbbbbbbbbbb..........
            .......bbb331111333333bbb.......
            .....cbb3331111113333333bbb.....
            ....cb33333311113333333111db....
            ...cb3111133333333333311111db...
            ..cbb1111113333333333311111ddc..
            .cbbd1111113333333333331111ddbc.
            cbbbdd11111333333111333311ddbbbc
            cbbbdddd1133333311111333bbbbbbbc
            ccbbbddddbbb33331111dbbbbbbbbbcc
            .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
            ..cccbbbbbbbbbbbbbbbbbbbbbbccc..
            .....cccccccccccccccccccccc.....
            ..........bbbdddd11dbb..........
            """))
        pause(500)
        Mushroom.set_image(img("""
            ..........bbbbbbbbbbbb..........
            .......bbb331111333333bbb.......
            .....cbb3331111113333333bbb.....
            ....cb33333311113333333111db....
            ...cb3111133333333333311111db...
            .ccbb1111113333333333311111ddcc.
            ccbbd1111113333333333331111ddbcc
            cbbbdd11111333333111333311ddbbbc
            cbbbdddd1133333311111333bbbbbbbc
            .cbbbddddbbb33331111dbbbbbbbbbc.
            .ccbbbbbbbbbbbbbbdddbbbbbbbbbcc.
            ...cccbbbbbbbbbbbbbbbbbbbbccc...
            ......cccccccccccccccccccc......
            ............bbbd11bb............
            ...........bbbdd111bb...........
            ..........bbbdddd11dbb..........
            """))
forever(on_forever3)

def on_forever4():
    global EnemyBossesProjectile
    for value5 in sprites.all_of_kind(SpriteKind.EnemyBoss):
        if value5.x < Hero.x:
            EnemyBossesProjectile = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . 2 2 2 2 2 2 . . . . . . .
                    . . 2 4 4 4 4 4 4 2 . . . . . .
                    . 2 4 5 5 5 5 5 4 2 2 2 . . . .
                    2 4 5 8 8 8 8 1 5 4 4 2 . . . .
                    2 4 5 8 6 6 6 1 1 5 4 2 2 . . .
                    2 4 5 8 6 9 1 1 1 1 5 4 4 2 . .
                    2 4 5 8 1 1 1 1 1 1 1 1 4 2 . .
                    2 4 5 8 6 9 1 1 1 1 5 4 4 2 . .
                    2 4 5 8 6 6 6 1 1 5 4 2 2 . . .
                    2 4 5 8 8 8 8 1 5 4 4 2 . . . .
                    . 2 4 5 5 5 5 5 4 2 2 2 . . . .
                    . . 2 4 4 4 4 4 4 2 . . . . . .
                    . . . 2 2 2 2 2 2 . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                value5,
                50,
                0)
            EnemyBossesProjectile.set_kind(SpriteKind.EnemyBossProjectile)
            EnemyBossesProjectile.start_effect(effects.halo)
        else:
            EnemyBossesProjectile = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . 2 2 2 2 2 2 . . .
                    . . . . . . 2 4 4 4 4 4 4 2 . .
                    . . . . 2 2 2 4 5 5 5 5 5 4 2 .
                    . . . . 2 4 4 5 1 8 8 8 8 5 4 2
                    . . . 2 2 4 5 1 1 6 6 6 8 5 4 2
                    . . 2 4 4 5 1 1 1 1 9 6 8 5 4 2
                    . . 2 4 1 1 1 1 1 1 1 1 8 5 4 2
                    . . 2 4 4 5 1 1 1 1 9 6 8 5 4 2
                    . . . 2 2 4 5 1 1 6 6 6 8 5 4 2
                    . . . . 2 4 4 5 1 8 8 8 8 5 4 2
                    . . . . 2 2 2 4 5 5 5 5 5 4 2 .
                    . . . . . . 2 4 4 4 4 4 4 2 . .
                    . . . . . . . 2 2 2 2 2 2 . . .
                    . . . . . . . . . . . . . . . .
                    """),
                value5,
                -50,
                0)
            EnemyBossesProjectile.set_kind(SpriteKind.EnemyBossProjectile)
            EnemyBossesProjectile.start_effect(effects.halo)
        pause(1500)
forever(on_forever4)

def on_forever5():
    if Hero.is_hitting_tile(CollisionDirection.BOTTOM) and Hero.tile_kind_at(TileDirection.BOTTOM, sprites.dungeon.hazard_lava1) and HeroFirePowerUp == 0:
        HeroStatusBar.value += -12.5
        Hero.vy = -50
        Hero.start_effect(effects.fire, 2000)
forever(on_forever5)

def on_forever6():
    global Fire
    for value6 in sprites.all_of_kind(SpriteKind.enemy):
        if value6.x < Hero.x:
            Fire = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . 4 4 4 2 2 2 . . . . . . .
                    . . 4 5 5 5 5 5 5 2 . . . . . .
                    . 4 5 5 5 5 5 5 5 2 2 2 . . . .
                    4 5 5 5 5 5 5 1 5 5 5 2 . . . .
                    4 5 5 5 5 5 5 1 1 5 5 2 2 . . .
                    4 5 5 5 5 5 1 1 1 1 5 5 5 2 . .
                    4 5 5 5 1 1 1 1 1 1 1 1 5 2 . .
                    4 5 5 5 5 5 1 1 1 1 5 5 5 2 . .
                    4 5 5 5 5 5 5 1 1 5 5 2 2 . . .
                    4 5 5 5 5 5 5 1 5 5 5 2 . . . .
                    . 4 5 5 5 5 5 5 5 2 2 2 . . . .
                    . . 4 5 5 5 5 5 5 2 . . . . . .
                    . . . 4 4 4 2 2 2 . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                value6,
                50,
                0)
            Fire.set_kind(SpriteKind.EnemyProjectile)
        else:
            Fire = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . 2 2 2 4 4 4 . . .
                    . . . . . . 2 5 5 5 5 5 5 4 . .
                    . . . . 2 2 2 5 5 5 5 5 5 5 4 .
                    . . . . 2 5 5 5 1 5 5 5 5 5 5 4
                    . . . 2 2 5 5 1 1 5 5 5 5 5 5 4
                    . . 2 5 5 5 1 1 1 1 5 5 5 5 5 4
                    . . 2 5 1 1 1 1 1 1 1 1 5 5 5 4
                    . . 2 5 5 5 1 1 1 1 5 5 5 5 5 4
                    . . . 2 2 5 5 1 1 5 5 5 5 5 5 4
                    . . . . 2 5 5 5 1 5 5 5 5 5 5 4
                    . . . . 2 2 2 5 5 5 5 5 5 5 4 .
                    . . . . . . 2 5 5 5 5 5 5 4 . .
                    . . . . . . . 2 2 2 4 4 4 . . .
                    . . . . . . . . . . . . . . . .
                    """),
                value6,
                -50,
                0)
            Fire.set_kind(SpriteKind.EnemyProjectile)
    pause(1500)
forever(on_forever6)

def on_forever7():
    for value7 in sprites.all_of_kind(SpriteKind.EnemyBoss):
        if value7.x < Hero.x:
            characterAnimations.loop_frames(value7,
                [img("""
                        . . . . c c c c c c c . . . . .
                        . . . c 6 7 7 7 7 7 6 c . . . .
                        . . c 6 7 c 6 6 6 6 c 7 c . . .
                        . . c 7 7 6 f 6 6 f 6 7 6 c . .
                        . . c 7 7 7 7 7 7 7 7 7 7 c . .
                        . . f 7 7 7 6 1 f f 1 8 7 f . .
                        . . f 7 7 7 f 1 f f 1 f 6 f . .
                        . . f 6 7 7 f 2 2 2 2 f f . . .
                        . . c f 6 7 7 2 2 2 2 f c c . .
                        . c 2 2 c c 7 7 7 7 7 7 7 7 c .
                        c 2 2 2 4 c f 7 7 7 7 5 5 5 7 c
                        c c 4 4 4 c c f 4 7 5 5 5 5 5 f
                        . . c 4 4 4 c 4 4 5 5 5 5 5 5 f
                        . . c 4 4 4 4 4 4 5 5 5 5 5 5 f
                        . . . c 4 4 4 4 5 5 5 5 5 5 f .
                        . . . . c c c c c c c c f f . .
                        """),
                    img("""
                        . . . c c c c c c c . . . . . .
                        . . c 7 f f 6 6 f f c . . . . .
                        . c 6 7 6 6 6 6 6 6 7 c . . . .
                        . c 7 7 7 7 7 7 7 7 7 7 c . . .
                        . c 7 7 7 6 1 f f 1 8 7 c . . .
                        . f 7 7 7 f 1 f f 1 f 6 f . . .
                        . f 7 7 7 f 2 2 2 2 f 6 f . . .
                        . f 6 7 7 f 2 2 2 2 f 6 c c . .
                        . . c f 7 7 2 2 2 2 7 7 7 7 c .
                        . c 2 2 c c 7 7 7 7 7 5 5 5 7 c
                        c 2 2 2 4 c f 7 7 7 5 5 5 5 5 f
                        c c 4 4 4 c c f 4 5 5 5 5 5 5 f
                        . . c 4 4 4 c 4 4 5 5 5 5 5 5 f
                        . . c 4 4 4 4 4 4 5 5 5 5 5 5 f
                        . . . c 4 4 4 4 4 5 5 5 5 5 f .
                        . . . . c c c c c c c c f f . .
                        """),
                    img("""
                        . . . c c c c c c c . . . . . .
                        . . c 7 f f 6 6 f f c . . . . .
                        . c 6 7 6 6 6 6 6 6 7 c . . . .
                        . c 7 7 7 7 7 7 7 7 7 7 c . . .
                        . c 7 7 7 6 1 f f 1 8 7 c . . .
                        . f 7 7 7 f 1 f f 1 f 6 f . . .
                        . f 7 7 7 f 2 2 2 2 f 6 f . . .
                        . f 6 7 7 f 2 2 2 2 f 6 c c . .
                        . . c f 7 7 2 2 2 2 7 7 7 7 c .
                        . c 2 2 c c 7 7 7 7 7 5 5 5 7 c
                        c 2 2 2 4 c f 7 7 7 5 5 5 5 5 f
                        c c 4 4 4 c c f 4 5 5 5 5 5 5 f
                        . . c 4 4 4 c 4 4 5 5 5 5 5 5 f
                        . . c 4 4 4 4 4 4 5 5 5 5 5 5 f
                        . . . c 4 4 4 4 4 5 5 5 5 5 f .
                        . . . . c c c c c c c c f f . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        c c c c c . . . . . . . . . . .
                        c 2 2 2 2 c c . . . . . . . . .
                        . c c 2 2 2 c c . . . . . . . .
                        . . . c 2 2 4 c . . . . . . . .
                        . . . c 4 4 4 c . . . . . . . .
                        . . c c 4 4 4 c c c c c c . . .
                        . c 4 4 4 c c 6 7 7 7 7 6 c . .
                        c c 4 4 4 c 7 7 7 7 7 7 7 7 c .
                        c 4 4 4 c 6 7 7 7 7 7 7 7 7 6 c
                        c 4 4 4 c 7 7 7 c 6 6 6 6 c 7 c
                        c 4 4 4 f 7 7 7 c c 6 6 c c 7 f
                        c 4 4 4 f 7 7 7 6 f 6 6 f 6 7 f
                        . c c 4 4 f 6 7 c 1 f f c 1 c .
                        . . . c c c c c c c c c c c c .
                        """),
                    img("""
                        c c c c c . . . . . . . . . . .
                        c 2 2 2 2 c c . . . . . . . . .
                        . c c 2 2 2 c c . . . . . . . .
                        . . . c 2 2 4 c . . . . . . . .
                        . . . c 4 4 4 c . . . . . . . .
                        . . c c 4 4 4 c . . . . . . . .
                        . c c 4 4 4 c c c c c c c . . .
                        . c 4 4 4 c c 6 7 7 7 7 6 c . .
                        c c 4 4 4 c 7 7 7 7 7 7 7 7 c .
                        c 4 4 4 c 6 7 7 7 7 7 7 7 7 6 c
                        c 4 4 4 c 7 7 7 c 6 6 6 6 c 7 c
                        c 4 4 4 f 7 7 7 c c 6 6 c c 7 f
                        c 4 4 4 f 7 7 7 6 f 6 6 f 6 7 f
                        . c 4 4 f 6 7 7 7 7 7 7 7 7 f .
                        . c c 4 4 f 6 7 c 1 f f c 1 c .
                        . . . c c c c c c c c c c c c .
                        """),
                    img("""
                        c c c c c . . . . . . . . . . .
                        c 2 2 2 2 c c . . . . . . . . .
                        . c c 2 2 2 c c . . . . . . . .
                        . . . c 2 2 4 c . . . . . . . .
                        . . . c 4 4 4 c . . . . . . . .
                        . . c c 4 4 4 c . . . . . . . .
                        . c c 4 4 4 c c c c c c c . . .
                        . c 4 4 4 c c 6 7 7 7 7 6 c . .
                        c c 4 4 4 c 7 7 7 7 7 7 7 7 c .
                        c 4 4 4 c 6 7 7 7 7 7 7 7 7 6 c
                        c 4 4 4 c 7 7 7 c 6 6 6 6 c 7 c
                        c 4 4 4 f 7 7 7 c c 6 6 c c 7 f
                        c 4 4 4 f 7 7 7 6 f 6 6 f 6 7 f
                        . c 4 4 f 6 7 7 7 7 7 7 7 7 f .
                        . c c 4 4 f 6 7 c 1 f f c 1 c .
                        . . . c c c c c c c c c c c c .
                        """)],
                500,
                characterAnimations.rule(Predicate.NOT_MOVING))
        else:
            characterAnimations.loop_frames(value7,
                [img("""
                        . . . . . c c c c c c c . . . .
                        . . . . c 6 7 7 7 7 7 6 c . . .
                        . . . c 7 c 6 6 6 6 c 7 6 c . .
                        . . c 6 7 6 f 6 6 f 6 7 7 c . .
                        . . c 7 7 7 7 7 7 7 7 7 7 c . .
                        . . f 7 8 1 f f 1 6 7 7 7 f . .
                        . . f 6 f 1 f f 1 f 7 7 7 f . .
                        . . . f f 2 2 2 2 f 7 7 6 f . .
                        . . c c f 2 2 2 2 7 7 6 f c . .
                        . c 7 7 7 7 7 7 7 7 c c 2 2 c .
                        c 7 5 5 5 7 7 7 7 f c 4 2 2 2 c
                        f 5 5 5 5 5 7 4 f c c 4 4 4 c c
                        f 5 5 5 5 5 5 4 4 c 4 4 4 c . .
                        f 5 5 5 5 5 5 4 4 4 4 4 4 c . .
                        . f 5 5 5 5 5 5 4 4 4 4 c . . .
                        . . f f c c c c c c c c . . . .
                        """),
                    img("""
                        . . . . . . c c c c c c c . . .
                        . . . . . c f f 6 6 f f 7 c . .
                        . . . . c 7 6 6 6 6 6 6 7 6 c .
                        . . . c 7 7 7 7 7 7 7 7 7 7 c .
                        . . . c 7 8 1 f f 1 6 7 7 7 c .
                        . . . f 6 f 1 f f 1 f 7 7 7 f .
                        . . . f 6 f 2 2 2 2 f 7 7 7 f .
                        . . c c 6 f 2 2 2 2 f 7 7 6 f .
                        . c 7 7 7 7 2 2 2 2 7 7 f c . .
                        c 7 5 5 5 7 7 7 7 7 c c 2 2 c .
                        f 5 5 5 5 5 7 7 7 f c 4 2 2 2 c
                        f 5 5 5 5 5 5 4 f c c 4 4 4 c c
                        f 5 5 5 5 5 5 4 4 c 4 4 4 c . .
                        f 5 5 5 5 5 5 4 4 4 4 4 4 c . .
                        . f 5 5 5 5 5 4 4 4 4 4 c . . .
                        . . f f c c c c c c c c . . . .
                        """),
                    img("""
                        . . . . . . c c c c c c c . . .
                        . . . . . c f f 6 6 f f 7 c . .
                        . . . . c 7 6 6 6 6 6 6 7 6 c .
                        . . . c 7 7 7 7 7 7 7 7 7 7 c .
                        . . . c 7 8 1 f f 1 6 7 7 7 c .
                        . . . f 6 f 1 f f 1 f 7 7 7 f .
                        . . . f 6 f 2 2 2 2 f 7 7 7 f .
                        . . c c 6 f 2 2 2 2 f 7 7 6 f .
                        . c 7 7 7 7 2 2 2 2 7 7 f c . .
                        c 7 5 5 5 7 7 7 7 7 c c 2 2 c .
                        f 5 5 5 5 5 7 7 7 f c 4 2 2 2 c
                        f 5 5 5 5 5 5 4 f c c 4 4 4 c c
                        f 5 5 5 5 5 5 4 4 c 4 4 4 c . .
                        f 5 5 5 5 5 5 4 4 4 4 4 4 c . .
                        . f 5 5 5 5 5 4 4 4 4 4 c . . .
                        . . f f c c c c c c c c . . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . c c c c c
                        . . . . . . . . . c c 2 2 2 2 c
                        . . . . . . . . c c 2 2 2 c c .
                        . . . . . . . . c 4 2 2 c . . .
                        . . . . . . . . c 4 4 4 c . . .
                        . . . c c c c c c 4 4 4 c c . .
                        . . c 6 7 7 7 7 6 c c 4 4 4 c .
                        . c 7 7 7 7 7 7 7 7 c 4 4 4 c c
                        c 6 7 7 7 7 7 7 7 7 6 c 4 4 4 c
                        c 7 c 6 6 6 6 c 7 7 7 c 4 4 4 c
                        f 7 c c 6 6 c c 7 7 7 f 4 4 4 c
                        f 7 6 f 6 6 f 6 7 7 7 f 4 4 4 c
                        . c 1 c f f 1 c 7 6 f 4 4 c c .
                        . c c c c c c c c c c c c . . .
                        """),
                    img("""
                        . . . . . . . . . . . c c c c c
                        . . . . . . . . . c c 2 2 2 2 c
                        . . . . . . . . c c 2 2 2 c c .
                        . . . . . . . . c 4 2 2 c . . .
                        . . . . . . . . c 4 4 4 c . . .
                        . . . . . . . . c 4 4 4 c c . .
                        . . . c c c c c c c 4 4 4 c c .
                        . . c 6 7 7 7 7 6 c c 4 4 4 c .
                        . c 7 7 7 7 7 7 7 7 c 4 4 4 c c
                        c 6 7 7 7 7 7 7 7 7 6 c 4 4 4 c
                        c 7 c 6 6 6 6 c 7 7 7 c 4 4 4 c
                        f 7 c c 6 6 c c 7 7 7 f 4 4 4 c
                        f 7 6 f 6 6 f 6 7 7 7 f 4 4 4 c
                        . f 7 7 7 7 7 7 7 7 6 f 4 4 c .
                        . c 1 c f f 1 c 7 6 f 4 4 c c .
                        . c c c c c c c c c c c c . . .
                        """),
                    img("""
                        . . . . . . . . . . . c c c c c
                        . . . . . . . . . c c 2 2 2 2 c
                        . . . . . . . . c c 2 2 2 c c .
                        . . . . . . . . c 4 2 2 c . . .
                        . . . . . . . . c 4 4 4 c . . .
                        . . . . . . . . c 4 4 4 c c . .
                        . . . c c c c c c c 4 4 4 c c .
                        . . c 6 7 7 7 7 6 c c 4 4 4 c .
                        . c 7 7 7 7 7 7 7 7 c 4 4 4 c c
                        c 6 7 7 7 7 7 7 7 7 6 c 4 4 4 c
                        c 7 c 6 6 6 6 c 7 7 7 c 4 4 4 c
                        f 7 c c 6 6 c c 7 7 7 f 4 4 4 c
                        f 7 6 f 6 6 f 6 7 7 7 f 4 4 4 c
                        . f 7 7 7 7 7 7 7 7 6 f 4 4 c .
                        . c 1 c f f 1 c 7 6 f 4 4 c c .
                        . c c c c c c c c c c c c . . .
                        """)],
                500,
                characterAnimations.rule(Predicate.NOT_MOVING))
forever(on_forever7)

def on_forever8():
    if Levels == 2 and HeroFirePowerUp == 1:
        tiles.set_tile_at(tiles.get_tile_location(28, 13),
            assets.tile("""
                myTile11
                """))
    elif Levels == 3 and HeroFirePowerUp == 1:
        tiles.set_tile_at(tiles.get_tile_location(27, 18),
            assets.tile("""
                myTile11
                """))
forever(on_forever8)

def on_forever9():
    if Levels == 2 and HeroWaterPowerUp == 1:
        tiles.set_tile_at(tiles.get_tile_location(28, 13),
            assets.tile("""
                myTile10
                """))
    elif Levels == 3 and HeroWaterPowerUp == 1:
        tiles.set_tile_at(tiles.get_tile_location(27, 18),
            assets.tile("""
                myTile10
                """))
forever(on_forever9)
