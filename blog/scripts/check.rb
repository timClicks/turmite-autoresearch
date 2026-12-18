# Check local targets after a build, including a project-site base path.
require "cgi"
require "json"
require "pathname"
require "uri"

root = Pathname.new(ARGV.fetch(0, "_site")).expand_path
baseurl = ARGV.fetch(1, "").sub(%r{/$}, "")
abort "Missing build: #{root}" unless root.directory?
errors = []
%w[index.html about/index.html experiments/index.html atlas/index.html experiments/manifest.json feed.xml 404.html assets/style.css].each do |path|
  errors << "Missing #{path}" unless root.join(path).file?
end
%w[Gemfile Gemfile.lock README.md scripts templates _drafts experiment-guides.tsv experiment-figures.json atlas.json].each do |path|
  errors << "Authoring file leaked: #{path}" if root.join(path).exist?
end
root.glob("**/*.html").sort.each do |file|
  file.read.scan(/(?:href|src)=["']([^"']+)["']/).flatten.each do |raw|
    url = CGI.unescapeHTML(raw)
    next if url.start_with?("#", "//") || url.match?(/\A[a-z][a-z0-9+.-]*:/i)

    path = URI::DEFAULT_PARSER.unescape(url.split(/[?#]/).first.to_s)
    next if path.empty?

    if path.start_with?("/")
      if !baseurl.empty? && path != baseurl && !path.start_with?(baseurl + "/")
        errors << "#{file.relative_path_from(root)}: link escapes baseurl: #{raw}"
        next
      end
      target = root.join(path.delete_prefix(baseurl).delete_prefix("/"))
    else
      target = file.dirname.join(path).cleanpath
    end
    target = target.join("index.html") if target.directory?
    errors << "#{file.relative_path_from(root)}: missing target: #{raw}" unless target.file?
  end
end
# Every machine-readable answer must also have a visible, linkable source.
faq = root.join("fieldnotes/index.html").read
schema = JSON.parse(faq[/<script type="application\/ld\+json">(.*?)<\/script>/m, 1])
questions = schema.fetch("mainEntity")
errors << "Fieldnotes FAQ missing questions" if questions.empty? || questions.size != faq.scan(/<h3 id=/).size
questions.each do |question|
  id = URI(question.fetch("url")).fragment
  answer = question.fetch("acceptedAnswer")
  block = faq[/<h3 id="#{Regexp.escape(id)}">(.*?)(?=<h3|<\/section>)/m, 1]
  visible = CGI.unescapeHTML(block.to_s)
  unless visible.include?(question.fetch("name")) && visible.include?(answer.fetch("text")) &&
         visible.include?(%Q(href="#{answer.fetch("citation")}"))
    errors << "Fieldnotes FAQ mismatch at #{id}"
  end
end
# Redirect pages (jekyll-redirect-from) carry absolute URLs, which the loop above skips as external.
redirects = 0
root.glob("**/*.html").sort.each do |file|
  target_url = file.read[/http-equiv="refresh" content="0; url=([^"]+)"/, 1] or next
  redirects += 1
  path = URI(CGI.unescapeHTML(target_url)).path
  unless baseurl.empty? || path.start_with?(baseurl + "/")
    errors << "#{file.relative_path_from(root)}: redirect escapes baseurl: #{target_url}"
    next
  end
  target = root.join(path.delete_prefix(baseurl).delete_prefix("/"))
  target = target.join("index.html") if target.directory?
  errors << "#{file.relative_path_from(root)}: redirect to missing page: #{target_url}" unless target.file?
end
abort errors.join("\n") unless errors.empty?
puts "Checked #{root.glob('**/*.html').size} HTML pages (#{redirects} redirects); local links and required outputs OK."
