# Fix conditional video requests in the local WEBrick preview server.
# A matching If-Range must return video bytes (206), never an empty 304.
# A stale validator requires the complete current file (200).
# https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.5
require 'webrick'

module Hamish
  module PreviewVideoRanges
    def do_GET(request, response)
      return super unless File.extname(@local_path).downcase == '.mp4' && request['if-range']

      original_range = request.header['range']
      original_validator = request.header.delete('if-range')
      validator = original_validator.join(', ')
      stat = File.stat(@local_path)
      etag = format('%x-%x-%x', stat.ino, stat.size, stat.mtime.to_i)
      matches = validator == etag
      unless matches
        begin
          matches = Time.httpdate(validator).to_i == stat.mtime.to_i
        rescue ArgumentError
          matches = false
        end
      end

      # Let WEBrick serve the requested bytes only when the file still matches.
      request.header.delete('range') unless matches
      super
    ensure
      # Preserve the original request for access logs and other handlers.
      if original_validator
        request.header['if-range'] = original_validator
        request.header['range'] = original_range if original_range
      end
    end
  end
end

WEBrick::HTTPServlet::DefaultFileHandler.prepend(Hamish::PreviewVideoRanges)
