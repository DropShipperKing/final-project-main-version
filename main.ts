namespace SpriteKind {
    export const EnemyProjectile = SpriteKind.create()
    export const BouncePad = SpriteKind.create()
    export const LavaEffect = SpriteKind.create()
    export const EnemyBoss = SpriteKind.create()
    export const EnemyBossProjectile = SpriteKind.create()
}
namespace StatusBarKind {
    export const EnemyBossHealth = StatusBarKind.create()
}
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.chestClosed, function (sprite7, location3) {
    info.changeScoreBy(1)
    tiles.setTileAt(location3, assets.tile`myTile0`)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile10`, function (sprite9, location5) {
    Levels += 1
    if (Levels == 2) {
        tiles.setCurrentTilemap(tilemap`level8`)
        spawnNewEnemies()
        FireEffectOverLava()
        sprites.destroyAllSpritesOfKind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img`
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
            `, SpriteKind.BouncePad)
        tiles.placeOnTile(Hero, tiles.getTileLocation(0, 6))
        tiles.placeOnTile(Mushroom, tiles.getTileLocation(18, 18))
        HeroStatusBar.value = 100
        game.splash("Level Two", "Well Done")
        game.splash("On this level you can receive a power up from one of the hidden chests")
        game.splash("But if you choose one you can not choose the other")
    } else if (Levels == 3) {
        tiles.setCurrentTilemap(tilemap`level7`)
        spawnNewEnemies()
        FireEffectOverLava()
        SpawnEnemyBosses()
        tiles.placeOnTile(Hero, tiles.getTileLocation(0, 7))
        sprites.destroyAllSpritesOfKind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img`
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
            `, SpriteKind.BouncePad)
        HeroStatusBar.value = 100
        tiles.placeOnTile(Mushroom, tiles.getTileLocation(2, 18))
        game.splash("Level Three", "Well Done")
    } else {
        game.gameOver(true)
    }
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.EnemyBoss, function (sprite, otherSprite) {
    if (invincible == 0) {
        invincible = 1
        HeroStatusBar.value += -20
        for (let index = 0; index < 4; index++) {
            Hero.setFlag(SpriteFlag.Invisible, true)
            pause(100)
            Hero.setFlag(SpriteFlag.Invisible, false)
            pause(100)
        }
        invincible = 0
    }
})
function SpawnEnemyBosses () {
    sprites.destroyAllSpritesOfKind(SpriteKind.EnemyBoss)
    for (let value of tiles.getTilesByType(assets.tile`myTile9`)) {
        EnemyBosses = sprites.create(img`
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
            `, SpriteKind.EnemyBoss)
        tiles.placeOnTile(EnemyBosses, value)
        tiles.setTileAt(value, assets.tile`transparency16`)
        statusbarenemybosses = statusbars.create(20, 4, StatusBarKind.EnemyBossHealth)
        statusbarenemybosses.setColor(7, 2, 7)
        statusbarenemybosses.setBarBorder(1, 15)
        statusbarenemybosses.setBarSize(20, 4)
        statusbarenemybosses.positionDirection(CollisionDirection.Top)
        statusbarenemybosses.attachToSprite(EnemyBosses)
    }
}
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    if (Hero.isHittingTile(CollisionDirection.Bottom) && HeroWaterPowerUp == 1) {
        Hero.vy = -200
    } else if (Hero.isHittingTile(CollisionDirection.Bottom)) {
        Hero.vy = -160
    }
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    if (HeroFirePowerUp == 1 && BulletCooldownRight == 0) {
        BulletCooldownRight += 1
        HeroPowerUpBulletRightFire = sprites.createProjectileFromSprite(img`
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
            `, Hero, 76, 0)
        HeroPowerUpBulletRightFire.startEffect(effects.fire)
        pause(300)
        BulletCooldownRight = 0
    } else if (HeroWaterPowerUp == 1 && BulletCooldownRight == 0) {
        BulletCooldownRight += 1
        HeroPowerUpBulletRightWater = sprites.createProjectileFromSprite(img`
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
            `, Hero, 76, 0)
        HeroPowerUpBulletRightWater.startEffect(effects.fountain)
        pause(300)
        BulletCooldownRight = 0
    } else if (BulletCooldownLeft == 0) {
        BulletCooldownRight += 1
        BulletRight = sprites.createProjectileFromSprite(img`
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
            `, Hero, 50, 0)
        pause(300)
        BulletCooldownRight = 0
    }
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (HeroFirePowerUp == 1 && BulletCooldownLeft == 0) {
        BulletCooldownLeft += 1
        HeroPowerUpBulletLeftFire = sprites.createProjectileFromSprite(img`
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
            `, Hero, -76, 0)
        HeroPowerUpBulletLeftFire.startEffect(effects.fire)
        pause(300)
        BulletCooldownLeft = 0
    } else if (HeroWaterPowerUp == 1 && BulletCooldownLeft == 0) {
        BulletCooldownLeft += 1
        HeroPowerUpBulletLeftWater = sprites.createProjectileFromSprite(img`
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
            `, Hero, -76, 0)
        HeroPowerUpBulletLeftWater.startEffect(effects.fountain)
        pause(300)
        BulletCooldownLeft = 0
    } else if (BulletCooldownRight == 0) {
        BulletCooldownLeft += 1
        BulletLeft = sprites.createProjectileFromSprite(img`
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
            `, Hero, -50, 0)
        pause(300)
        BulletCooldownLeft = 0
    }
})
statusbars.onZero(StatusBarKind.EnemyBossHealth, function (status) {
    sprites.destroy(status.spriteAttachedTo())
})
function FireEffectOverLava () {
    sprites.destroyAllSpritesOfKind(SpriteKind.LavaEffect)
    for (let value2 of tiles.getTilesByType(assets.tile`myTile8`)) {
        FireEffect = sprites.create(img`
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
            `, SpriteKind.LavaEffect)
        tiles.placeOnTile(FireEffect, value2)
        tiles.setTileAt(value2, assets.tile`transparency16`)
        FireEffect.startEffect(effects.fire)
        FireEffect.setFlag(SpriteFlag.Invisible, true)
    }
}
sprites.onOverlap(SpriteKind.Player, SpriteKind.EnemyBossProjectile, function (sprite10, otherSprite5) {
    HeroStatusBar.value += -50
    sprites.destroy(otherSprite5)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile1`, function (sprite2, location) {
    info.changeScoreBy(3)
    tiles.setTileAt(location, assets.tile`myTile2`)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.EnemyBoss, function (sprite6, otherSprite4) {
    info.changeScoreBy(5)
    statusbars.getStatusBarAttachedTo(StatusBarKind.EnemyBossHealth, otherSprite4).value += -20
    sprites.destroy(sprite6)
})
statusbars.onZero(StatusBarKind.EnemyHealth, function (status2) {
    sprites.destroy(status2.spriteAttachedTo())
})
statusbars.onZero(StatusBarKind.Health, function (status3) {
    game.gameOver(false)
})
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Projectile, function (sprite5, otherSprite3) {
    info.changeScoreBy(1)
    statusbars.getStatusBarAttachedTo(StatusBarKind.EnemyHealth, sprite5).value += -50
    sprites.destroy(otherSprite3)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile11`, function (sprite11, location6) {
    Levels += 1
    if (Levels == 2) {
        tiles.setCurrentTilemap(tilemap`level8`)
        spawnNewEnemies()
        FireEffectOverLava()
        sprites.destroyAllSpritesOfKind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img`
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
            `, SpriteKind.BouncePad)
        tiles.placeOnTile(Hero, tiles.getTileLocation(0, 6))
        tiles.placeOnTile(Mushroom, tiles.getTileLocation(18, 18))
        HeroStatusBar.value = 100
        game.splash("Level Two", "Well Done")
        game.splash("On this level you can receive a power up from one of the hidden chests")
        game.splash("But if you choose one you can not choose the other")
    } else if (Levels == 3) {
        tiles.setCurrentTilemap(tilemap`level7`)
        spawnNewEnemies()
        FireEffectOverLava()
        SpawnEnemyBosses()
        tiles.placeOnTile(Hero, tiles.getTileLocation(0, 7))
        sprites.destroyAllSpritesOfKind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img`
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
            `, SpriteKind.BouncePad)
        HeroStatusBar.value = 100
        tiles.placeOnTile(Mushroom, tiles.getTileLocation(2, 18))
        game.splash("Level Three", "Well Done")
    } else {
        game.gameOver(true)
    }
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile5`, function (sprite8, location4) {
    if (HeroFirePowerUp == 0) {
        info.changeScoreBy(3)
        HeroWaterPowerUp = 1
        tiles.setTileAt(location4, assets.tile`myTile6`)
        Hero.setImage(img`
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
            `)
    } else {
        info.changeScoreBy(3)
        tiles.setTileAt(location4, assets.tile`myTile6`)
    }
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.collectibleInsignia, function (sprite12, location7) {
    Levels += 1
    if (Levels == 2) {
        tiles.setCurrentTilemap(tilemap`level8`)
        spawnNewEnemies()
        FireEffectOverLava()
        sprites.destroyAllSpritesOfKind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img`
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
            `, SpriteKind.BouncePad)
        tiles.placeOnTile(Hero, tiles.getTileLocation(0, 6))
        tiles.placeOnTile(Mushroom, tiles.getTileLocation(18, 18))
        HeroStatusBar.value = 100
        game.splash("Level Two", "Well Done")
        game.splash("On this level you can receive a power up from one of the hidden chests")
        game.splash("But if you choose one you can not choose the other")
    } else if (Levels == 3) {
        tiles.setCurrentTilemap(tilemap`level7`)
        spawnNewEnemies()
        FireEffectOverLava()
        SpawnEnemyBosses()
        tiles.placeOnTile(Hero, tiles.getTileLocation(0, 7))
        sprites.destroyAllSpritesOfKind(SpriteKind.BouncePad)
        Mushroom = sprites.create(img`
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
            `, SpriteKind.BouncePad)
        HeroStatusBar.value = 100
        tiles.placeOnTile(Mushroom, tiles.getTileLocation(2, 18))
        game.splash("Level Three", "Well Done")
    } else {
        game.gameOver(true)
    }
})
sprites.onOverlap(SpriteKind.EnemyProjectile, SpriteKind.Player, function (sprite3, otherSprite2) {
    if (invincible == 0) {
        invincible = 1
        HeroStatusBar.value += -12.5
        sprites.destroy(sprite3)
        for (let index = 0; index < 4; index++) {
            Hero.setFlag(SpriteFlag.Invisible, true)
            pause(100)
            Hero.setFlag(SpriteFlag.Invisible, false)
            pause(100)
        }
        invincible = 0
    }
})
function spawnNewEnemies () {
    sprites.destroyAllSpritesOfKind(SpriteKind.Enemy)
    sprites.destroyAllSpritesOfKind(SpriteKind.Projectile)
    for (let value3 of tiles.getTilesByType(assets.tile`myTile`)) {
        enemyBasic = sprites.create(img`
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
            `, SpriteKind.Enemy)
        tiles.placeOnTile(enemyBasic, value3)
        tiles.setTileAt(value3, assets.tile`transparency16`)
        statusbarenemybasic = statusbars.create(20, 4, StatusBarKind.EnemyHealth)
        statusbarenemybasic.setColor(7, 2, 7)
        statusbarenemybasic.setStatusBarFlag(StatusBarFlag.SmoothTransition, true)
        statusbarenemybasic.setBarSize(20, 4)
        statusbarenemybasic.positionDirection(CollisionDirection.Top)
        statusbarenemybasic.attachToSprite(enemyBasic)
        statusbarenemybasic.setBarBorder(1, 15)
    }
}
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite13, otherSprite6) {
    if (invincible == 0) {
        invincible = 1
        HeroStatusBar.value += -12.5
        for (let index = 0; index < 4; index++) {
            Hero.setFlag(SpriteFlag.Invisible, true)
            pause(100)
            Hero.setFlag(SpriteFlag.Invisible, false)
            pause(100)
        }
        invincible = 0
    }
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile3`, function (sprite4, location2) {
    if (HeroWaterPowerUp == 0) {
        info.changeScoreBy(3)
        HeroFirePowerUp = 1
        tiles.setTileAt(location2, assets.tile`myTile4`)
        Hero.setImage(img`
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
            `)
    } else {
        info.changeScoreBy(3)
        tiles.setTileAt(location2, assets.tile`myTile4`)
    }
})
let Fire: Sprite = null
let EnemyBossesProjectile: Sprite = null
let statusbarenemybasic: StatusBarSprite = null
let enemyBasic: Sprite = null
let FireEffect: Sprite = null
let BulletLeft: Sprite = null
let HeroPowerUpBulletLeftWater: Sprite = null
let HeroPowerUpBulletLeftFire: Sprite = null
let BulletRight: Sprite = null
let HeroPowerUpBulletRightWater: Sprite = null
let HeroPowerUpBulletRightFire: Sprite = null
let statusbarenemybosses: StatusBarSprite = null
let EnemyBosses: Sprite = null
let Levels = 0
let HeroFirePowerUp = 0
let HeroWaterPowerUp = 0
let BulletCooldownRight = 0
let BulletCooldownLeft = 0
let invincible = 0
let HeroStatusBar: StatusBarSprite = null
let Hero: Sprite = null
let Mushroom: Sprite = null
scene.setBackgroundImage(img`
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
    `)
tiles.setCurrentTilemap(tilemap`level0`)
Mushroom = sprites.create(img`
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
    `, SpriteKind.BouncePad)
Hero = sprites.create(img`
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
    `, SpriteKind.Player)
tiles.placeOnTile(Hero, tiles.getTileLocation(0, 5))
tiles.placeOnTile(Mushroom, tiles.getTileLocation(27, 18))
HeroStatusBar = statusbars.create(60, 10, StatusBarKind.Health)
HeroStatusBar.setColor(7, 2, 7)
HeroStatusBar.setStatusBarFlag(StatusBarFlag.SmoothTransition, true)
HeroStatusBar.setBarBorder(1, 15)
HeroStatusBar.setOffsetPadding(-43, 5)
HeroStatusBar.positionDirection(CollisionDirection.Bottom)
FireEffectOverLava()
spawnNewEnemies()
controller.moveSprite(Hero, 100, 0)
scene.cameraFollowSprite(Hero)
Hero.ay = 250
invincible = 0
BulletCooldownLeft = 0
BulletCooldownRight = 0
HeroWaterPowerUp = 0
HeroFirePowerUp = 0
Levels = 1
game.splash("Welcome to heaven")
game.splash("Press Q/A to shoot left", "Press E/B to shoot right")
forever(function () {
    for (let value4 of sprites.allOfKind(SpriteKind.Enemy)) {
        if (value4.x < Hero.x) {
            characterAnimations.loopFrames(
            value4,
            [img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `],
            250,
            characterAnimations.rule(Predicate.NotMoving)
            )
        } else {
            characterAnimations.loopFrames(
            value4,
            [img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `],
            250,
            characterAnimations.rule(Predicate.NotMoving)
            )
        }
    }
})
forever(function () {
    if (HeroFirePowerUp == 1) {
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `,img`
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
            `,img`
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
            `,img`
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
            `],
        500,
        characterAnimations.rule(Predicate.MovingRight)
        )
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `,img`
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
            `,img`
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
            `,img`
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
            `],
        500,
        characterAnimations.rule(Predicate.MovingLeft)
        )
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `],
        500,
        characterAnimations.rule(Predicate.NotMoving)
        )
    } else if (HeroWaterPowerUp == 1) {
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `,img`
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
            `,img`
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
            `,img`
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
            `],
        500,
        characterAnimations.rule(Predicate.MovingRight)
        )
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `,img`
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
            `,img`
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
            `,img`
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
            `],
        500,
        characterAnimations.rule(Predicate.MovingLeft)
        )
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `],
        500,
        characterAnimations.rule(Predicate.NotMoving)
        )
    } else {
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `,img`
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
            `,img`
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
            `,img`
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
            `],
        500,
        characterAnimations.rule(Predicate.MovingRight)
        )
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `,img`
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
            `,img`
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
            `,img`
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
            `],
        500,
        characterAnimations.rule(Predicate.MovingLeft)
        )
        characterAnimations.loopFrames(
        Hero,
        [img`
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
            `],
        500,
        characterAnimations.rule(Predicate.NotMoving)
        )
    }
})
forever(function () {
    if (Hero.overlapsWith(Mushroom)) {
        Hero.vy = -250
        Mushroom.setImage(img`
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
            `)
        pause(500)
        Mushroom.setImage(img`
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
            `)
    }
})
forever(function () {
    for (let value5 of sprites.allOfKind(SpriteKind.EnemyBoss)) {
        if (value5.x < Hero.x) {
            EnemyBossesProjectile = sprites.createProjectileFromSprite(img`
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
                `, value5, 50, 0)
            EnemyBossesProjectile.setKind(SpriteKind.EnemyBossProjectile)
            EnemyBossesProjectile.startEffect(effects.halo)
        } else {
            EnemyBossesProjectile = sprites.createProjectileFromSprite(img`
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
                `, value5, -50, 0)
            EnemyBossesProjectile.setKind(SpriteKind.EnemyBossProjectile)
            EnemyBossesProjectile.startEffect(effects.halo)
        }
        pause(1500)
    }
})
forever(function () {
    if (Hero.isHittingTile(CollisionDirection.Bottom) && Hero.tileKindAt(TileDirection.Bottom, sprites.dungeon.hazardLava1) && HeroFirePowerUp == 0) {
        HeroStatusBar.value += -12.5
        Hero.vy = -50
        Hero.startEffect(effects.fire, 2000)
    }
})
forever(function () {
    for (let value6 of sprites.allOfKind(SpriteKind.Enemy)) {
        if (value6.x < Hero.x) {
            Fire = sprites.createProjectileFromSprite(img`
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
                `, value6, 50, 0)
            Fire.setKind(SpriteKind.EnemyProjectile)
        } else {
            Fire = sprites.createProjectileFromSprite(img`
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
                `, value6, -50, 0)
            Fire.setKind(SpriteKind.EnemyProjectile)
        }
    }
    pause(1500)
})
forever(function () {
    for (let value7 of sprites.allOfKind(SpriteKind.EnemyBoss)) {
        if (value7.x < Hero.x) {
            characterAnimations.loopFrames(
            value7,
            [img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `],
            500,
            characterAnimations.rule(Predicate.NotMoving)
            )
        } else {
            characterAnimations.loopFrames(
            value7,
            [img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `,img`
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
                `],
            500,
            characterAnimations.rule(Predicate.NotMoving)
            )
        }
    }
})
forever(function () {
    if (Levels == 2 && HeroFirePowerUp == 1) {
        tiles.setTileAt(tiles.getTileLocation(28, 13), assets.tile`myTile11`)
    } else if (Levels == 3 && HeroFirePowerUp == 1) {
        tiles.setTileAt(tiles.getTileLocation(27, 18), assets.tile`myTile11`)
    }
})
forever(function () {
    if (Levels == 2 && HeroWaterPowerUp == 1) {
        tiles.setTileAt(tiles.getTileLocation(28, 13), assets.tile`myTile10`)
    } else if (Levels == 3 && HeroWaterPowerUp == 1) {
        tiles.setTileAt(tiles.getTileLocation(27, 18), assets.tile`myTile10`)
    }
})
