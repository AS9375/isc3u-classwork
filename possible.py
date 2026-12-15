import pygame
import sys

class EclipseSimulation:
    def __init__(self):
        """
        Step 1: Setup and Initialization
        This runs once at the very beginning to configure the game window and assets.
        """
        pygame.init()
        
        # Window constraints
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Solar Eclipse Simulation")
        
        # Timing controller to maintain steady performance
        self.clock = pygame.time.Clock()
        self.fps = 60
        
        # Positioning layout (Placing the Sun in the dead center)
        self.center_x = self.screen_width // 2
        self.center_y = self.screen_height // 2
        self.sun_radius = 80
        self.moon_radius = 81  # Marginally wider than the sun for a clean total cover
        
        # Dynamic states (The moon starts off-screen left and moves right)
        self.moon_x = -self.moon_radius
        self.moon_y = self.center_y
        self.speed = 2 

    def run(self):
        """
        Step 2: The Main Animation Loop
        This loops continuously, handling logic and updates frame-by-frame.
        """
        running = True
        while running:
            # --- Event Handling Phase ---
            # Listen to system events to see if the user clicks the "X" close button
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # --- Mathematical Logic Phase ---
            # 1. Track the horizontal space between the Moon's center and the Sun's center
            distance = abs(self.moon_x - self.center_x)
            
            # 2. Establish how close the moon must be before the sky reacts (400 pixels away)
            fade_threshold = 400
            darkness_factor = 0.0

            if distance < fade_threshold:
                # Converts distance into a 0.0 to 1.0 scale. 
                # 1.0 means perfect alignment (totality). 0.0 means too far away.
                darkness_factor = 1.0 - (distance / fade_threshold)

            # 3. Calculate Sky Color via Linear Interpolation
            # Fades downward from vibrant Sky Blue (135, 206, 235) to Pitch Black (0, 0, 0)
            sky_r = int(135 * (1.0 - darkness_factor))
            sky_g = int(206 * (1.0 - darkness_factor))
            sky_b = int(235 * (1.0 - darkness_factor))
            sky_color = (sky_r, sky_g, sky_b)

            # --- Drawing/Rendering Phase ---
            # 4. Wipe the screen clean by filling it with our current sky color
            self.screen.fill(sky_color)

            # 5. Render Corona (The solar atmosphere glowing at total eclipse)
            if distance < 15:
                # Intensify the glow alpha ratio the closer the moon matches the sun center
                glow_alpha = 1.0 - (distance / 15)
                corona_radius = self.sun_radius + int(10 * glow_alpha)
                pygame.draw.circle(self.screen, (255, 255, 240), (self.center_x, self.center_y), corona_radius)

            # 6. Render the stationary Yellow Sun
            sun_color = (255, 223, 34)
            pygame.draw.circle(self.screen, sun_color, (self.center_x, self.center_y), self.sun_radius)

            # 7. Render the moving Moon
            # By applying the exact same sky_color to the moon, it works like a cloaked cutout masking the sun
            pygame.draw.circle(self.screen, sky_color, (int(self.moon_x), int(self.moon_y)), self.moon_radius)

            # --- Physics Update Phase ---
            # 8. Shift the moon forward for the next frame
            self.moon_x += self.speed

            # 9. Reset the cycle once the moon drifts completely out of frame to the right
            if self.moon_x > self.screen_width + self.moon_radius:
                self.moon_x = -self.moon_radius

            # --- Frame Submission Phase ---
            # Push everything we drew onto the monitor and wait to lock the framerate
            pygame.display.flip()
            self.clock.tick(self.fps)

        # Safely shut down window resources when exiting the loop
        pygame.quit()
        sys.exit()

# This tells Python to execute the code immediately if this specific script is opened
if __name__ == "__main__":
    simulation = EclipseSimulation()
    simulation.run()
