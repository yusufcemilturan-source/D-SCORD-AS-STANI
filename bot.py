import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents, help_command=None)


class Car:
    def __init__(self, renk: str, marka: str):
        self.renk = renk
        self.marka = marka

    def info(self) -> str:
        return f'🚗 Bu araç **{self.renk}** renkli bir **{self.marka}**.'
RENKLER = ['kırmızı', 'mavi', 'yeşil', 'siyah', 'beyaz', 'gri', 'sarı', 'turuncu', 'mor', 'kahverengi']

OZELLIKLER = """**Merhaba, ben sizin asistanınızım!** 👋

İşte yapabildiklerim:

➕ `/topla 2 3` → İki sayıyı toplar
🎲 `/zar 2d6` → NdN formatında zar atar
🤔 `/sec elma armut kiraz` → Seçenekler arasından birini seçer
🔁 `/tekrarla 3 merhaba` → Bir mesajı tekrar eder
📅 `/katildi @kullanıcı` → Bir üyenin sunucuya ne zaman katıldığını söyler
😎 `/havali bot` → Botun havalı olup olmadığını söyler
🚗 `/car kırmızı toyota` → Renk ve markaya göre bir araç oluşturur

Bu listeyi tekrar görmek için `/yardim` yazabilirsiniz."""


def mesaj_kanali_bul(guild):
    kanal = guild.system_channel
    if kanal is None or not kanal.permissions_for(guild.me).send_messages:
        kanal = None
        for k in guild.text_channels:
            if k.permissions_for(guild.me).send_messages:
                kanal = k
                break
    return kanal


@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yapıldı (ID: {bot.user.id})')
    print('------')
    for guild in bot.guilds:
        kanal = mesaj_kanali_bul(guild)
        if kanal is not None:
            await kanal.send(OZELLIKLER)


@bot.event
async def on_guild_join(guild):
    kanal = mesaj_kanali_bul(guild)
    if kanal is not None:
        await kanal.send(OZELLIKLER)


@bot.command()
async def yardim(ctx):
    await ctx.send(OZELLIKLER)


@bot.command()
async def topla(ctx, sayi1: int, sayi2: int):
    await ctx.send(sayi1 + sayi2)


@bot.command()
async def zar(ctx, zar: str):
    try:
        adet, limit = map(int, zar.split('d'))
    except Exception:
        await ctx.send('Format NdN şeklinde olmalı! Örnek: /zar 2d6')
        return

    sonuc = ', '.join(str(random.randint(1, limit)) for _ in range(adet))
    await ctx.send(sonuc)


@bot.command()
async def sec(ctx, *secenekler: str):
    await ctx.send(random.choice(secenekler))


@bot.command()
async def tekrarla(ctx, kere: int, mesaj='tekrar ediyorum...'):
    for _ in range(kere):
        await ctx.send(mesaj)


@bot.command()
async def katildi(ctx, uye: discord.Member):
    if uye.joined_at is None:
        await ctx.send(f'{uye} için katılma tarihi yok.')
    else:
        await ctx.send(f'{uye} şu tarihte katıldı: {discord.utils.format_dt(uye.joined_at)}')


@bot.command(name='car')
async def car_komutu(ctx, *, metin: str):
    kelimeler = metin.split()
    renk = None
    for kelime in kelimeler:
        if kelime.lower() in RENKLER:
            renk = kelime
            kelimeler.remove(kelime)
            break

    if renk is None or not kelimeler:
        await ctx.send('Kullanım: /car renk marka (örnek: /car yeşil bmw)')
        return

    marka = ' '.join(kelimeler)
    araba = Car(renk, marka)
    await ctx.send(araba.info())

@bot.group()
async def havali(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send(f'Hayır, {ctx.subcommand_passed} havalı değil')


@havali.command(name='bot')
async def _bot(ctx):
    await ctx.send('Evet, bot havalı.')


bot.run("TOKEN")