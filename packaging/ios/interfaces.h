// Minimal public API declarations for arm64 cross-compilation without an SDK.
typedef _Bool BOOL;
typedef struct { double x, y, width, height; } CGRect;
enum { NSUTF8StringEncoding = 4 };
@class UIApplication, NSDictionary, NSString;
__attribute__((objc_root_class))
@interface NSObject
+ (instancetype)alloc;
- (instancetype)init;
@end
@protocol UIApplicationDelegate
@end
@interface NSString : NSObject
+ (instancetype)stringWithContentsOfFile:(NSString *)path encoding:(unsigned long)encoding error:(id *)error;
@end
@interface NSBundle : NSObject
+ (instancetype)mainBundle;
- (NSString *)pathForResource:(NSString *)name ofType:(NSString *)type;
@end
@interface UIScreen : NSObject
+ (instancetype)mainScreen;
- (CGRect)bounds;
@end
@interface UIView : NSObject
@end
@interface UIViewController : NSObject
@property(nonatomic,strong) UIView *view;
@end
@interface UIWindow : UIView
- (instancetype)initWithFrame:(CGRect)frame;
@property(nonatomic,strong) UIViewController *rootViewController;
- (void)makeKeyAndVisible;
@end
@interface WKWebViewConfiguration : NSObject
@property(nonatomic) unsigned long mediaTypesRequiringUserActionForPlayback;
@end
@interface WKWebView : UIView
- (instancetype)initWithFrame:(CGRect)frame configuration:(WKWebViewConfiguration *)config;
- (id)loadHTMLString:(NSString *)page baseURL:(id)url;
@end
extern int UIApplicationMain(int, char **, NSString *, NSString *);
