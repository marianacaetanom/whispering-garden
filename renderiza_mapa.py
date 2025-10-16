import pygame
from pytmx import load_pygame, TiledTileLayer

class Mapa: # Código extraído de https://www.youtube.com/watch?v=5SPpQiXw7tY
    def __init__(self, tmx_file):
        # Carrega o arquivo TMX usando pytmx

        self.tmx_data = load_pygame(tmx_file)
        self.width = self.tmx_data.width * self.tmx_data.tilewidth
        self.height = self.tmx_data.height * self.tmx_data.tileheight

    def draw(self, tela):
        # Renderiza o mapa na tela

        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, TiledTileLayer):
                for x, y, gid in layer:
                    tile = self. tmx_data.get_tile_image_by_gid(gid)
                    if tile:
                        tela.blit(tile, [x * self.tmx_data.tilewidth, y * self.tmx_data.tileheight])