import collections 
import collections.abc
from pptx import Presentation
from pptx.util import Pt
import re

def create_presentation():
    prs = Presentation('Review 1A PPT (1).pptx')
    
    # Delete existing slides
    xml_slides = prs.slides._sldIdLst
    slides = list(xml_slides)
    for slide in slides:
        xml_slides.remove(slide)
        
    with open('project-3.md', 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Split by # or ## at the start of a line
    sections = re.split(r'\n#{1,2} ', '\n' + content)
    
    for section in sections:
        if not section.strip():
            continue
            
        lines = section.strip().split('\n')
        title = lines[0].strip()
        
        # Clean up markdown from title
        title = title.replace('*', '').replace('#', '').strip()
        
        body_lines = []
        for line in lines[1:]:
            line = line.strip()
            if not line:
                continue
            # basic cleanup
            line = line.replace('**', '')
            line = line.replace('__', '')
            line = line.replace('>', '')
            body_lines.append(line)
                
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        try:
            slide.placeholders[0].text = title
        except:
            pass
            
        try:
            tf = slide.placeholders[1].text_frame
            tf.clear()
            for bl in body_lines:
                p = tf.add_paragraph()
                if bl.startswith('- '):
                    p.text = bl[2:]
                    p.level = 1
                else:
                    p.text = bl
                    p.level = 0
                p.font.size = Pt(14)
        except Exception as e:
            print(f"Error on slide {title}: {e}")
            pass

    prs.save('QGuard-HPC_MD_Presentation.pptx')
    print("Saved QGuard-HPC_MD_Presentation.pptx")

if __name__ == '__main__':
    create_presentation()
