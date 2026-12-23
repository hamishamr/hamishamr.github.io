# A responsive media gallery authored entirely in Markdown.
# Separate cards with --- inside {% gallery %} ... {% endgallery %}.
# The existing theme supplies the grid, image sizing and caption styles.
require 'rexml/document'

module Hamish
  class Gallery < Liquid::Block
    def render(context)
      converter = context.registers[:site].find_converter_instance(Jekyll::Converters::Markdown)
      grid = REXML::Element.new('div')
      grid.add_attribute('class', 'research-grid mb-4')
      # Card contents are already rendered; do not parse them as Markdown twice.
      grid.add_attribute('markdown', '0')

      super.split(/^---\s*$/).reject { |text| text.strip.empty? }.each do |text|
        content = REXML::Document.new("<div>#{converter.convert(text)}</div>").root
        heading = content.elements['h3']
        paragraph = content.elements.to_a.find { |node| node.name == 'p' && node.elements['img'] }
        raise ArgumentError, 'Each gallery card needs a heading and one image or video.' unless heading && paragraph
        image = paragraph.elements['img']
        content.delete_element(heading)
        content.delete_element(paragraph)
        # Allow Markdown utility classes, such as h-auto for a multi-panel figure.
        image_classes = ['research-thumb object-fit-contain bg-white', image.attributes['class']]
        image.add_attribute('class', image_classes.compact.join(' '))
        # Retain heading anchors for links to individual cases.
        heading.add_attribute('class', 'research-title text-white')

        card = grid.add_element('article', {'class' => 'research-card d-flex flex-column'})
        if image.attributes['src'].end_with?('.mp4')
          card.add_element(image)
        else
          button = card.add_element('button', {
            'type' => 'button', 'class' => 'p-0 border-0 w-100 bg-white',
            'data-figure' => image.attributes['src'],
            'data-caption' => heading.texts.map(&:value).join,
            'aria-label' => "Enlarge #{image.attributes['alt']}"
          })
          button.add_element(image)
        end
        body = card.add_element('div', {'class' => 'research-body bg-dark text-white flex-grow-1'})
        body.add_element(heading)
        content.elements.to_a.each do |element|
          element.add_attribute('class', 'text-white small mb-0')
          body.add_element(element)
        end
      end
      "\n#{grid}\n"
    end
  end
end

Liquid::Template.register_tag('gallery', Hamish::Gallery)
