# frozen_string_literal: true

module JekyllThemeResume
  # Renders a JSON Resume export (already HTML-free and privacy-filtered) as plain text or Markdown.
  # shortcut: text is not Markdown-escaped, escape if a field needs literal * or # at line start.
  module AtsTextRenderer
    HEADS = {
      "work" => %w[position name], "volunteer" => %w[position organization],
      "education" => %w[studyType area institution], "certificates" => %w[name issuer],
      "awards" => %w[title awarder], "skills" => %w[name], "languages" => %w[language], "interests" => %w[name],
      "projects" => %w[name], "publications" => %w[name publisher], "references" => %w[name]
    }.freeze
    BODY = %w[location summary description reference score url].freeze
    LISTS = %w[highlights courses keywords].freeze
    NOTE = { "skills" => "level", "languages" => "fluency" }.freeze

    module_function

    # order: JekyllThemeResume::JsonResumeExporter::SECTIONS keys in display order; titles: locale section_titles.
    def render(document, order:, titles:, present:, format:)
      markdown = format == :md
      lines = header(document["basics"] || {}, markdown)
      order.each do |section, target|
        entries = document[target]
        next if !entries.is_a?(Array) || entries.empty?

        title = titles[section] || section.capitalize
        lines.push("", markdown ? "## #{title}" : title.upcase)
        entries.each { |entry| lines.concat(entry_lines(target, entry, present, markdown)) }
      end
      "#{lines.join("\n").gsub(/\n{3,}/, "\n\n")}\n"
    end

    def header(basics, markdown)
      contact = [basics["email"], basics["phone"], basics["url"]].compact.join(" | ")
      place = basics["location"].is_a?(Hash) ? basics["location"].values_at("city", "region", "countryCode").compact.join(", ") : nil
      lines = [markdown ? "# #{basics['name']}" : basics["name"].to_s.upcase]
      [basics["label"], place, contact].each { |line| lines << line unless line.to_s.empty? }
      lines.push("", basics["summary"]) if basics["summary"]
      lines
    end

    def entry_lines(target, entry, present, markdown)
      head = HEADS[target].filter_map { |key| entry[key] }.join(", ")
      note = entry[NOTE[target]]
      head = "#{head} (#{note})" if note
      lines = ["", markdown ? "### #{head}" : head]
      dates = dates(entry, present)
      lines << (markdown ? "*#{dates}*" : "\t#{dates}") if dates
      BODY.each do |key|
        value = entry[key]
        next if value.to_s.empty?

        lines << value.to_s
      end
      LISTS.each { |key| lines.concat(list(key, entry[key], markdown)) }
      lines
    end

    def list(key, values, markdown)
      return [] unless values.is_a?(Array) && !values.empty?
      return [values.join(", ")] if key == "keywords"

      values.map { |item| markdown ? "- #{item}" : "* #{item}" }
    end

    def dates(entry, present)
      first = entry["startDate"] || entry["date"] || entry["releaseDate"]
      last = entry["endDate"] || (present if entry["startDate"])
      [first, last].compact.join(" - ") unless first.nil? && last.nil?
    end
  end
end
