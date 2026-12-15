<?php
/**
 * Lomonaco Masonry theme.
 *
 * The design comes from site/build.py. site/wp_theme.py turns that build into this theme:
 * the header, footer and 404 page live in parts/, and every page's content lives in content/.
 * On the first visit after the theme is switched on (or after a theme update), lm_setup()
 * creates the WordPress pages from content/, sets the home page and tidies the defaults.
 * A page someone has edited in WordPress is never overwritten by a theme update.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

require_once __DIR__ . '/version.php'; // LM_VERSION, LM_SETUP_VERSION: written by wp_theme.py

/* ------------------------------------------------------------------ Basics */

add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
} );

function lm_tokens( $s ) {
	return str_replace(
		array( '%%HOME%%', '%%THEME%%' ),
		array( untrailingslashit( home_url() ), get_template_directory_uri() ),
		$s
	);
}

function lm_part( $name ) {
	$file = get_template_directory() . '/parts/' . $name . '.html';
	return is_readable( $file ) ? lm_tokens( file_get_contents( $file ) ) : '';
}

/** The page's key in content/ (stable even if the page's address is changed in WordPress). */
function lm_key( $post_id = 0 ) {
	$post_id = $post_id ? $post_id : get_queried_object_id();
	return $post_id ? (string) get_post_meta( $post_id, '_lm_key', true ) : '';
}

/** Header with the current section marked in the menu. */
function lm_nav() {
	$html = lm_part( 'nav' );
	if ( is_singular() ) {
		$href = (string) get_post_meta( get_queried_object_id(), '_lm_nav', true );
		if ( $href ) {
			$html = preg_replace( '/href="' . preg_quote( $href, '/' ) . '"/', 'href="' . $href . '" aria-current="page"', $html, 1 );
		}
	}
	return $html;
}

/* ------------------------------------------------------------------ Styles and scripts */

add_action( 'wp_enqueue_scripts', function () {
	$uri = get_template_directory_uri();
	wp_enqueue_style( 'lm-fonts', 'https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:ital,wght@1,500&family=Inter:wght@400;500;600&display=swap', array(), null );
	wp_enqueue_style( 'lm-site', $uri . '/assets/css/site.css', array(), LM_VERSION );
	wp_enqueue_script( 'lm-site', $uri . '/assets/js/site.js', array(), LM_VERSION, array( 'in_footer' => true, 'strategy' => 'defer' ) );
	if ( is_admin_bar_showing() ) {
		wp_add_inline_style( 'lm-site', '.admin-bar .hdr{top:32px}@media (max-width:782px){.admin-bar .hdr{top:46px}}@media (max-width:600px){.admin-bar .hdr{top:0}}' );
	}
	if ( ! lm_key() && ! is_404() ) {
		wp_add_inline_style( 'lm-site', '.lm-default{padding:56px 0 72px}.lm-default .entry > *{max-width:760px}.lm-default img{max-width:100%;height:auto}' );
	}
}, 20 );

// The design brings its own styles: leave out WordPress's block and global styles on the front end.
add_action( 'wp_enqueue_scripts', function () {
	if ( ! lm_key() && ! is_404() ) {
		return; // pages made later in WordPress keep the block styles they were built with
	}
	foreach ( array( 'wp-block-library', 'wp-block-library-theme', 'classic-theme-styles', 'global-styles' ) as $h ) {
		wp_dequeue_style( $h );
	}
}, 100 );
add_action( 'init', function () {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'wp_head', 'wp_generator' );
	remove_action( 'wp_head', 'rsd_link' );
	remove_action( 'wp_head', 'wlwmanifest_link' );
	remove_action( 'wp_head', 'wp_shortlink_wp_head' );
	remove_action( 'wp_head', 'rel_canonical' ); // each page prints its own canonical link
	remove_action( 'wp_body_open', 'wp_global_styles_render_svg_filters' );
} );

add_filter( 'wp_resource_hints', function ( $urls, $type ) {
	if ( 'preconnect' === $type ) {
		$urls[] = 'https://fonts.googleapis.com';
		$urls[] = array( 'href' => 'https://fonts.gstatic.com', 'crossorigin' );
	}
	return $urls;
}, 10, 2 );

// Show the page content exactly as designed (no curly-quote or image rewriting).
remove_filter( 'the_content', 'wptexturize' );
remove_filter( 'the_content', 'convert_smilies', 20 );
add_filter( 'the_content', function ( $c ) {
	return lm_key() ? lm_tokens( $c ) : $c;
}, 1 );
add_action( 'wp', function () { // keep the design's own image loading attributes
	if ( lm_key() ) {
		remove_filter( 'the_content', 'wp_filter_content_tags', 12 );
	}
} );

/* ------------------------------------------------------------------ Head: title, description, schema */

add_action( 'wp_head', function () {
	echo "<script>document.documentElement.classList.add('js')</script>\n";
}, 0 );

add_action( 'wp_head', function () {
	if ( is_singular() ) {
		$head = (string) get_post_meta( get_queried_object_id(), '_lm_head', true );
		if ( $head ) {
			echo lm_tokens( $head ) . "\n";
			return;
		}
	}
	echo '<meta name="theme-color" content="#1A1817">' . "\n";
}, 1 );

// Google Ads tag on every page. Sent forms land on /thank-you/, which Google Ads counts as a lead
// (a page load whose URL contains "thank-you"). LM_GADS_CALL, once set, counts taps on the phone number.
add_action( 'wp_head', function () {
	$id = defined( 'LM_GADS_ID' ) ? preg_replace( '/[^A-Za-z0-9-]/', '', LM_GADS_ID ) : '';
	if ( ! $id ) {
		return;
	}
	$call = defined( 'LM_GADS_CALL' ) ? preg_replace( '#[^A-Za-z0-9/_-]#', '', LM_GADS_CALL ) : '';
	echo '<script async src="https://www.googletagmanager.com/gtag/js?id=' . esc_attr( $id ) . '"></script>' . "\n";
	echo "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','" . esc_js( $id ) . "');"
		. ( $call ? "window.lmAdsCall='" . esc_js( $call ) . "';" : '' ) . "</script>\n";
}, 3 );

// Pages kept out of search results and the sitemap (the thank-you page): listed by the build in pages.json.
function lm_noindex_ids() {
	$ids = array();
	foreach ( (array) get_option( 'lm_noindex', array() ) as $slug ) {
		$p = get_page_by_path( $slug );
		if ( $p ) {
			$ids[] = (int) $p->ID;
		}
	}
	return $ids;
}
add_filter( 'wp_robots', function ( $robots ) {
	if ( is_page() && in_array( (int) get_queried_object_id(), lm_noindex_ids(), true ) ) {
		$robots['noindex'] = true;   // links on the page still count (follow)
	}
	return $robots;
} );
add_filter( 'wp_sitemaps_posts_query_args', function ( $args, $post_type ) {
	if ( 'page' === $post_type ) {
		$ids = lm_noindex_ids();
		if ( $ids ) {
			$args['post__not_in'] = array_merge( isset( $args['post__not_in'] ) ? (array) $args['post__not_in'] : array(), $ids );
		}
	}
	return $args;
}, 10, 2 );

// Tab and home-screen icons, unless one is chosen in WordPress (Appearance > Customize > Site Identity).
// Each address carries the file's date, so browsers that keep icons a long time pick up a new one.
add_action( 'wp_head', function () {
	if ( has_site_icon() ) {
		return;
	}
	$v   = static function ( $file ) {
		return file_exists( $file ) ? '?v=' . filemtime( $file ) : '';
	};
	$dir = get_template_directory() . '/assets/img/';
	$uri = get_template_directory_uri() . '/assets/img/';
	$ico = ABSPATH . 'favicon.ico';
	if ( file_exists( $ico ) ) {
		echo '<link rel="icon" href="' . esc_url( home_url( '/favicon.ico' ) . $v( $ico ) ) . '" sizes="32x32">' . "\n";
	}
	echo '<link rel="icon" href="' . esc_url( $uri . 'favicon.svg' . $v( $dir . 'favicon.svg' ) ) . '" type="image/svg+xml">' . "\n";
	echo '<link rel="apple-touch-icon" href="' . esc_url( $uri . 'apple-touch-icon.png' . $v( $dir . 'apple-touch-icon.png' ) ) . '">' . "\n";
}, 2 );

add_filter( 'pre_get_document_title', function ( $title ) {
	if ( is_404() ) {
		return 'Page not found | Lomonaco Masonry';
	}
	if ( is_singular() ) {
		$t = (string) get_post_meta( get_queried_object_id(), '_lm_title', true );
		if ( $t ) {
			return $t;
		}
	}
	return $title;
} );

add_filter( 'wp_sitemaps_add_provider', function ( $provider, $name ) {
	return 'users' === $name ? false : $provider;
}, 10, 2 );

// Author archives would show the admin login name and a thin list of pages: send them home.
add_action( 'template_redirect', function () {
	if ( is_author() ) {
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}
	// WordPress makes archive pages for categories, tags and dates. This site has no posts, so they would be empty pages
	// that answer "200 OK" (like /category/uncategorized/). Answer "not found" instead, so search engines skip them.
	if ( is_category() || is_tag() || is_date() || is_tax() ) {
		global $wp_query;
		$wp_query->set_404();
		status_header( 404 );
		nocache_headers();
	}
} );

/* ------------------------------------------------------------------ Browser caching */
// Hostinger's default .htaccess gives every response a one-week browser cache (ExpiresDefault), pages included, so a
// visitor could keep seeing an old page for days after an update. Pages tell browsers to check back on every visit.
// CSS, JS and images keep their long cache: their links carry the theme version, so an update loads new ones.
add_filter( 'wp_headers', function ( $headers ) {
	if ( ! is_admin() ) {
		$headers['Cache-Control'] = 'no-cache, max-age=0, must-revalidate';
		$headers['Expires']       = 'Wed, 11 Jan 1984 05:00:00 GMT';
	}
	return $headers;
} );

/* ------------------------------------------------------------------ Setup: create the pages */

function lm_content_file( $name ) {
	$f = get_template_directory() . '/content/' . $name;
	return is_readable( $f ) ? file_get_contents( $f ) : '';
}

function lm_find_page( $key ) {
	$q = get_posts( array(
		'post_type'      => 'page',
		'post_status'    => array( 'publish', 'draft', 'pending', 'private', 'future' ),
		'meta_key'       => '_lm_key',
		'meta_value'     => $key,
		'posts_per_page' => 1,
		'fields'         => 'ids',
	) );
	return $q ? (int) $q[0] : 0;
}

function lm_setup() {
	if ( get_option( 'lm_setup_version' ) === LM_SETUP_VERSION ) {
		return;
	}
	// One request at a time.
	if ( ! add_option( 'lm_setup_lock', time(), '', false ) ) {
		if ( time() - (int) get_option( 'lm_setup_lock' ) < 120 ) {
			return;
		}
		update_option( 'lm_setup_lock', time(), false );
	}

	$data = json_decode( lm_content_file( 'pages.json' ), true );
	if ( ! is_array( $data ) || empty( $data['pages'] ) ) {
		delete_option( 'lm_setup_lock' );
		return;
	}
	$first = ( false === get_option( 'lm_setup_version' ) );
	$kses = (bool) has_filter( 'content_save_pre', 'wp_filter_post_kses' );
	kses_remove_filters(); // the pages carry the design's own markup (drawings, forms)
	$kept = array();
	$ids  = array();

	foreach ( $data['pages'] as $i => $p ) {
		$key     = $p['key'];
		$content = lm_content_file( $key . '.html' );
		$src     = md5( $content );
		$id      = lm_find_page( $key );

		if ( ! $id ) {
			$id = wp_insert_post( wp_slash( array(
				'post_type'      => 'page',
				'post_status'    => 'publish',
				'post_title'     => $p['title'],
				'post_name'      => $p['slug'],
				'post_content'   => $content,
				'menu_order'     => $i,
				'comment_status' => 'closed',
				'ping_status'    => 'closed',
			) ), true );
			if ( is_wp_error( $id ) ) {
				continue;
			}
			update_post_meta( $id, '_lm_key', $key );
			update_post_meta( $id, '_lm_hash', md5( get_post_field( 'post_content', $id, 'raw' ) ) );
			update_post_meta( $id, '_lm_src', $src );
		} elseif ( get_post_meta( $id, '_lm_src', true ) !== $src ) {
			$current = get_post_field( 'post_content', $id, 'raw' );
			if ( md5( $current ) === get_post_meta( $id, '_lm_hash', true ) ) {
				wp_update_post( wp_slash( array( 'ID' => $id, 'post_content' => $content ) ) );
				update_post_meta( $id, '_lm_hash', md5( get_post_field( 'post_content', $id, 'raw' ) ) );
				update_post_meta( $id, '_lm_src', $src );
			} else {
				$kept[] = $key; // edited in WordPress: keep those edits
			}
		}
		update_post_meta( $id, '_lm_title', wp_slash( $p['doc_title'] ) );
		update_post_meta( $id, '_lm_nav', $p['nav'] );
		update_post_meta( $id, '_lm_head', wp_slash( lm_content_file( $key . '.head.html' ) ) );
		$ids[ $key ] = $id;
	}
	if ( $kses ) {
		kses_init_filters();
	}

	if ( ! empty( $ids['index'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $ids['index'] );
	}
	if ( '/%postname%/' !== get_option( 'permalink_structure' ) ) {
		global $wp_rewrite;
		$wp_rewrite->set_permalink_structure( '/%postname%/' );
	}
	if ( $first ) {
		update_option( 'blogname', 'Lomonaco Masonry' );
		update_option( 'blogdescription', 'Made to be leaned on' );
		update_option( 'timezone_string', 'America/New_York' );
		update_option( 'blog_public', '0' ); // pre-launch: ask search engines not to index yet
		update_option( 'default_comment_status', 'closed' );
		foreach ( array( array( 'sample-page', 'page' ), array( 'hello-world', 'post' ) ) as $d ) {
			$old = get_page_by_path( $d[0], OBJECT, $d[1] );
			if ( $old && ! get_post_meta( $old->ID, '_lm_key', true ) ) {
				wp_trash_post( $old->ID );
			}
		}
	}
	// Replaced pages: take the old copy down unless someone edited it in WordPress.
	$retired = isset( $data['retired'] ) && is_array( $data['retired'] ) ? $data['retired'] : array();
	foreach ( $retired as $old_key => $new_slug ) {
		$old_id = lm_find_page( $old_key );
		if ( $old_id && 'trash' !== get_post_status( $old_id )
			&& md5( get_post_field( 'post_content', $old_id, 'raw' ) ) === get_post_meta( $old_id, '_lm_hash', true ) ) {
			wp_trash_post( $old_id );
		}
	}
	update_option( 'lm_retired', $retired, true );
	lm_apply_site_email( isset( $data['site'] ) ? $data['site'] : array() );
	lm_apply_launch( isset( $data['site'] ) ? $data['site'] : array() );
	update_option( 'lm_noindex', isset( $data['site']['noindex'] ) ? array_map( 'sanitize_title', (array) $data['site']['noindex'] ) : array(), true );
	flush_rewrite_rules( false );
	update_option( 'lm_setup_kept', $kept, false );
	update_option( 'lm_setup_version', LM_SETUP_VERSION );
	delete_option( 'lm_setup_lock' );
	do_action( 'litespeed_purge_all' ); // clear LiteSpeed Cache so visitors see the new pages
}
add_action( 'init', 'lm_setup', 20 );

// Old addresses of replaced pages (and any ad still pointing at them) go to the new page, keeping the query string.
add_action( 'template_redirect', function () {  // before WordPress guesses a similar page
	if ( ! is_404() ) {
		return;
	}
	$retired = get_option( 'lm_retired', array() );
	$path    = trim( (string) wp_parse_url( isset( $_SERVER['REQUEST_URI'] ) ? wp_unslash( $_SERVER['REQUEST_URI'] ) : '', PHP_URL_PATH ), '/' );
	if ( is_array( $retired ) && isset( $retired[ $path ] ) ) {
		$qs = isset( $_SERVER['QUERY_STRING'] ) && '' !== $_SERVER['QUERY_STRING'] ? '?' . wp_unslash( $_SERVER['QUERY_STRING'] ) : '';
		wp_safe_redirect( home_url( '/' . $retired[ $path ] . '/' ) . $qs, 301 );
		exit;
	}
}, 1 );

/**
 * Business email from the build (CONFIG email): used for the inspection form and as the
 * WordPress admin email. Only replaces a placeholder or the value this theme set before,
 * never an address someone chose in WordPress.
 */
function lm_apply_site_email( $site ) {
	$email = isset( $site['email'] ) ? sanitize_email( $site['email'] ) : '';
	if ( ! $email ) {
		return;
	}
	$ours = array_merge( isset( $site['placeholder_emails'] ) ? (array) $site['placeholder_emails'] : array(), array( (string) get_option( 'lm_site_email' ) ) );
	$ours = array_filter( array_map( 'strtolower', $ours ) );
	$form = strtolower( (string) get_option( 'lm_form_to' ) );
	if ( '' === $form || in_array( $form, $ours, true ) ) {
		update_option( 'lm_form_to', $email );
	}
	if ( in_array( strtolower( (string) get_option( 'admin_email' ) ), $ours, true ) ) {
		update_option( 'admin_email', $email );
	}
	add_filter( 'send_email_change_email', '__return_false' );
	foreach ( get_users( array( 'role' => 'administrator' ) ) as $u ) {
		if ( in_array( strtolower( $u->user_email ), $ours, true ) ) {
			wp_update_user( array( 'ID' => $u->ID, 'user_email' => $email ) );
		}
	}
	remove_filter( 'send_email_change_email', '__return_false' );
	update_option( 'lm_site_email', $email, false );
}

/**
 * Launch day: once the build says the site is public (CONFIG prelaunch False), let search engines in by
 * turning off Settings > Reading > "Discourage search engines". Done once only, so the owner can change it later.
 */
function lm_apply_launch( $site ) {
	if ( empty( $site['public'] ) || get_option( 'lm_launched' ) ) {
		return;
	}
	update_option( 'blog_public', '1' );
	update_option( 'lm_launched', gmdate( 'c' ), false );
}

/* ------------------------------------------------------------------ Inspection request form */

add_action( 'init', function () {
	register_post_type( 'lm_request', array(
		'labels'       => array(
			'name'          => 'Inspection requests',
			'singular_name' => 'Inspection request',
			'menu_name'     => 'Requests',
			'edit_item'     => 'Inspection request',
			'not_found'     => 'No requests yet.',
		),
		'public'       => false,
		'show_ui'      => true,
		'show_in_menu' => true,
		'menu_position'=> 21,
		'menu_icon'    => 'dashicons-email-alt',
		'supports'     => array( 'title', 'editor' ),
		'capability_type' => 'post',
		'capabilities' => array( 'create_posts' => 'do_not_allow' ),
		'map_meta_cap' => true,
	) );
} );

function lm_request() {
	$v = function ( $k ) {
		return isset( $_POST[ $k ] ) ? sanitize_text_field( wp_unslash( $_POST[ $k ] ) ) : '';
	};
	if ( '' !== $v( 'company_site' ) ) {
		wp_send_json_success(); // filled-in trap field: a bot
	}
	$ip   = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	$gate = 'lm_req_' . md5( $ip );
	$n    = (int) get_transient( $gate );
	if ( $n >= 5 ) {
		wp_send_json_error( array( 'message' => 'Too many requests.' ), 429 );
	}
	set_transient( $gate, $n + 1, HOUR_IN_SECONDS );

	$name  = $v( 'name' );
	$phone = $v( 'phone' );
	if ( '' === $name || '' === $phone ) {
		wp_send_json_error( array( 'message' => 'Name and phone are required.' ), 400 );
	}
	$email    = isset( $_POST['email'] ) ? sanitize_email( wp_unslash( $_POST['email'] ) ) : '';
	$services = isset( $_POST['service'] ) ? array_map( 'sanitize_text_field', (array) wp_unslash( $_POST['service'] ) ) : array();
	$message  = isset( $_POST['message'] ) ? sanitize_textarea_field( wp_unslash( $_POST['message'] ) ) : '';
	$from     = isset( $_SERVER['HTTP_REFERER'] ) ? esc_url_raw( wp_unslash( $_SERVER['HTTP_REFERER'] ) ) : '';
	$reach    = in_array( $v( 'contact_pref' ), array( 'Text', 'Call', 'Email' ), true ) ? $v( 'contact_pref' ) : '';
	$day      = substr( $v( 'pref_day' ), 0, 60 );
	$time     = substr( $v( 'pref_time' ), 0, 40 );

	$lines = array(
		'Name: ' . $name,
		'Phone: ' . $phone,
		'Email: ' . ( $email ? $email : '(none)' ),
	);
	if ( $reach ) {
		$lines[] = 'Reply by: ' . $reach;
	}
	if ( $day || $time ) {
		$lines[] = 'Preferred visit: ' . ( $day ? $day : 'any weekday' ) . ', ' . ( $time ? $time : 'any time' );
	}
	if ( $v( 'town' ) ) {
		$lines[] = 'Town: ' . $v( 'town' );
	}
	if ( $v( 'role' ) ) {
		$lines[] = 'Trade: ' . $v( 'role' );
	}
	$lines[] = 'Needs a look: ' . ( $services ? implode( ', ', $services ) : '(not ticked)' );
	$lines[] = '';
	$lines[] = $message ? $message : '(no message)';
	$lines[] = '';
	$lines[] = 'Sent from: ' . $from;
	$body = implode( "\n", $lines );

	// Which form sent it: the page's address, e.g. free-masonry-inspection or chimney-stone-repair.
	$page = $from ? trim( (string) wp_parse_url( $from, PHP_URL_PATH ), '/' ) : '';
	$page = $page ? $page : 'home page';
	$offer = $v( 'offer_code' );
	if ( $v( 'role' ) ) {
		$subject = 'New trade referral: ' . $name . ' (' . $v( 'role' ) . ')';
	} elseif ( $offer ) {
		$subject = 'New offer request: ' . $name . ' (' . $page . ', code ' . $offer . ')';
	} else {
		$subject = 'New inspection request: ' . $name . ' (' . $page . ')';
	}
	if ( $reach ) {
		$subject .= ' · reply by ' . strtolower( $reach );
	}

	// Every lead goes to the business inbox (LM_LEAD_EMAIL, set in the site build). An address chosen
	// under Settings > General gets a copy too.
	$lead = defined( 'LM_LEAD_EMAIL' ) ? sanitize_email( LM_LEAD_EMAIL ) : '';
	$copy = sanitize_email( (string) get_option( 'lm_form_to' ) );
	$to   = $lead ? array( $lead ) : array( $copy ? $copy : get_option( 'admin_email' ) );
	if ( $lead && $copy && strtolower( $copy ) !== strtolower( $lead ) ) {
		$to[] = $copy;
	}

	// Send from the business address on this domain, not the server's own noreply address,
	// which mail filters treat as spam.
	$sender  = ( defined( 'LM_LEAD_EMAIL' ) && LM_LEAD_EMAIL ) ? LM_LEAD_EMAIL : $to[0];
	$headers = array( 'From: Lomonaco Masonry Website <' . $sender . '>' );
	if ( $email ) {
		$headers[] = 'Reply-To: ' . $name . ' <' . $email . '>';
	}
	$envelope = function ( $mailer ) use ( $sender ) {
		$mailer->Sender = $sender; // envelope sender (Return-Path) on the same domain
	};
	add_action( 'phpmailer_init', $envelope );
	$sent = wp_mail( $to, $subject, $body, $headers );
	remove_action( 'phpmailer_init', $envelope );

	wp_insert_post( array(
		'post_type'    => 'lm_request',
		'post_status'  => 'private',
		'post_title'   => $name . ' · ' . $phone . ( $sent ? '' : ' · email not sent' ),
		'post_content' => esc_html( $body ),
	) );

	wp_send_json_success( array( 'mailed' => (bool) $sent ) );
}
add_action( 'admin_post_nopriv_lm_request', 'lm_request' );
add_action( 'admin_post_lm_request', 'lm_request' );

add_action( 'admin_init', function () {
	register_setting( 'general', 'lm_form_to', array( 'type' => 'string', 'sanitize_callback' => 'sanitize_email' ) );
	add_settings_field( 'lm_form_to', 'Also send website leads to', function () {
		printf(
			'<input type="email" name="lm_form_to" id="lm_form_to" value="%s" class="regular-text"><p class="description">%s</p>',
			esc_attr( get_option( 'lm_form_to' ) ),
			'Every lead form on the website always emails ' . esc_html( defined( 'LM_LEAD_EMAIL' ) ? LM_LEAD_EMAIL : get_option( 'admin_email' ) ) . '. An address here gets a copy too. Every request is also saved under Requests in this dashboard.'
		);
	}, 'general', 'default', array( 'label_for' => 'lm_form_to' ) );
} );
