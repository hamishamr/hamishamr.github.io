# Keep contributor content in Markdown, separated with ---.
# The template provides the cards and responsive two-column layout.
require 'rexml/document'

module Hamish
  class Contributors < Liquid::Block
    def render(context)
      converter = context.registers[:site].find_converter_instance(Jekyll::Converters::Markdown)
      row = REXML::Element.new('div')
      row.add_attributes('class' => 'row g-4', 'markdown' => '0')

      super.split(/^---\s*$/).reject { |text| text.strip.empty? }.each do |text|
        content = REXML::Document.new("<div>#{converter.convert(text)}</div>").root
        content.elements['h3']&.add_attribute('class', 'pi-name')
        column = row.add_element('article', {'class' => 'col-md-6'})
        card = column.add_element('div', {'class' => 'team-card pi-card d-block h-100'})
        content.elements.to_a.each { |element| card.add_element(element) }
      end
      "\n#{row}\n"
    end
  end
end

Liquid::Template.register_tag('contributors', Hamish::Contributors)
