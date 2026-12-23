# MP4 files use the same readable Markdown syntax as images.
# Optional poster="..." supplies a preview. Playback starts only on request.
require 'rexml/document'
require 'digest'

Jekyll::Hooks.register :pages, :post_convert do |page|
  page.content = page.content.gsub(/<img\b[^>]*>/) do |markup|
    next markup unless markup.match?(/src=['"][^'"]+\.mp4['"]/)
    image = REXML::Document.new(markup.sub(/\/?>\z/, ' />')).root
    source = image.attributes['src'].to_s
    next markup unless source.match?(/\.mp4\z/i)

    # Replacing a movie must also change its URL: browsers cache byte ranges.
    site = page.site
    local_path = source.delete_prefix(site.config.fetch('baseurl', '').to_s)
    movie = File.join(site.source, local_path.delete_prefix('/'))
    if File.file?(movie)
      version = Digest::SHA256.file(movie).hexdigest[0, 12]
      source = "#{source}?v=#{version}"
    end

    video = REXML::Element.new('video')
    video.add_attributes(
      'src' => source, 'controls' => 'controls', 'playsinline' => 'playsinline',
      'preload' => 'metadata',
      'class' => ['w-100', image.attributes['class']].compact.join(' '),
      'aria-label' => image.attributes['alt'].to_s
    )
    poster = image.attributes['poster']
    video.add_attribute('poster', poster) if poster
    fallback = video.add_element('a', {'href' => source})
    fallback.text = "Open video: #{image.attributes['alt']}"
    video.to_s
  end
end
