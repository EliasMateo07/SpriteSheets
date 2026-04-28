import pygame
import os

# Initialize Pygame
pygame.init()
card_width = 88 
card_height = 124

sprite_sheet_paths = {
    'Hearts': 'SpriteSheets\Hearts - Top Down 88x124.png',
    'Diamonds': 'SpriteSheets\Diamonds - Top Down 88x124.png',
    'Clubs': 'SpriteSheets\Clubs - Top Down 88x124.png',
    'Spades': 'SpriteSheets\Spades - Top Down 88x124.png'
}
#coords to each card
card_coords = [
    (0, 0), (88, 0), (176, 0), (264, 0), (352, 0), (440, 0), (528, 0), (616, 0), (704, 0), (792, 0),
    (0, 124), (88, 124), (176, 124), (264, 124), (352, 124), (440, 124), (528, 124), (616, 124), (704, 124), (792, 124),
    (0, 248), (88, 248), (176, 248)
]

# Create directories to save the extracted card images
output_directory_base = "extracted_cards"
if not os.path.exists(output_directory_base):
    os.makedirs(output_directory_base)

# Extract and save cards for each suit
for suit, sprite_sheet_path in sprite_sheet_paths.items():
    output_directory = os.path.join(output_directory_base, suit)
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)

    sprite_sheet = pygame.image.load(sprite_sheet_path)
    valid_card_indices = []

    #extract the card
    for i, (x, y) in enumerate(card_coords):
        if x < sprite_sheet.get_width() and y < sprite_sheet.get_height():
            card_surface = pygame.Surface((card_width, card_height), pygame.SRCALPHA)
            card_surface.blit(sprite_sheet, (0, 0), (x, y, card_width, card_height))
            pygame.image.save(card_surface, os.path.join(output_directory, f"card_{len(valid_card_indices) + 1}.png"))
            valid_card_indices.append(i)
