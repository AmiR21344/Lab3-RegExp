#!/usr/bin/env python3
"""
Generate PNG screenshots of challenge outputs
"""

import subprocess
import os
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

def create_screenshot_png(challenge_num, output_text):
    """Create a PNG image from challenge output."""
    
    # Image settings
    width = 1200
    height = 1600
    background_color = (30, 30, 30)  # Dark gray
    text_color = (0, 255, 0)  # Green (terminal-like)
    title_color = (255, 255, 100)  # Yellow
    padding = 40
    
    # Create image
    img = Image.new('RGB', (width, height), background_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a monospace font
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 14)
        label_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        label_font = ImageFont.load_default()
    
    y_offset = padding
    
    # Draw title
    title = f"Challenge {challenge_num} Output"
    draw.text((padding, y_offset), title, fill=title_color, font=title_font)
    y_offset += 50
    
    # Draw timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    draw.text((padding, y_offset), f"Generated: {timestamp}", fill=(150, 150, 150), font=label_font)
    y_offset += 30
    
    # Draw separator
    draw.line([(padding, y_offset), (width - padding, y_offset)], fill=(100, 100, 100), width=2)
    y_offset += 20
    
    # Draw output text
    lines = output_text.split('\n')
    for line in lines:
        if y_offset > height - padding:
            # Create new image if content exceeds height
            break
        
        # Draw text
        draw.text((padding, y_offset), line, fill=text_color, font=text_font)
        y_offset += 22
    
    return img

def run_challenge(challenge_num):
    """Run a challenge and capture its output."""
    try:
        result = subprocess.run(
            ['python3', f'4.{challenge_num}/exercise.py'],
            capture_output=True,
            text=True,
            timeout=10,
            cwd='/workspaces/Lab3-RegExp'
        )
        return result.stdout + (result.stderr if result.stderr else "")
    except Exception as e:
        return f"Error running challenge: {str(e)}"

def main():
    """Generate screenshots for all challenges."""
    
    # Create output directory
    os.makedirs('screenshot_pngs', exist_ok=True)
    
    print("=" * 70)
    print("Generating PNG Screenshots for All Challenges")
    print("=" * 70)
    print()
    
    for challenge_num in range(1, 11):
        print(f"Processing Challenge {challenge_num}...", end=" ", flush=True)
        
        # Run challenge
        output = run_challenge(challenge_num)
        
        # Create screenshot
        img = create_screenshot_png(challenge_num, output)
        
        # Save as PNG
        filename = f'screenshot_pngs/challenge_{challenge_num:02d}_output.png'
        img.save(filename)
        
        print(f"✓ Saved to {filename}")
    
    print()
    print("=" * 70)
    print("All screenshots generated successfully!")
    print("Location: /workspaces/Lab3-RegExp/screenshot_pngs/")
    print("=" * 70)
    
    # List generated files
    print("\nGenerated files:")
    for i in range(1, 11):
        filename = f'screenshot_pngs/challenge_{i:02d}_output.png'
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"  ✓ challenge_{i:02d}_output.png ({size} bytes)")

if __name__ == "__main__":
    main()
